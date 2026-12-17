"""Guard rails for the Windows (no Docker) installation in deploy/windows.

PowerShell is not run against a real server here; these tests pin the parts
that would silently break production: what runs at boot, under which account,
the nightly backup, and the firewall staying limited to the office network."""

import logging
import re
from pathlib import Path

from django.conf import settings

ROOT = Path(settings.BASE_DIR)
WIN = ROOT / "deploy" / "windows"


def script(name):
    """Script text without comment lines, so commented-out code does not count."""
    text = (WIN / name).read_text(encoding="utf-8")
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))


def test_requirements_pin_the_windows_server_packages():
    requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
    assert any(re.fullmatch(r"waitress==[\d.]+", line) for line in requirements)
    assert any(re.fullmatch(r"whitenoise==[\d.]+", line) for line in requirements)


# --- start.ps1: what runs at every boot ---------------------------------------------

def test_start_updates_schema_and_static_files_before_serving():
    text = script("start.ps1")
    migrate = text.index("manage.py migrate --noinput")
    collect = text.index("manage.py collectstatic --noinput")
    serve = text.index("manage.py serve")
    assert migrate < serve and collect < serve


def test_start_restarts_the_server_if_it_stops():
    text = script("start.ps1")
    loop = re.search(r"while \(\$true\) \{(.*)\n\}", text, re.S)
    assert loop and "manage.py serve" in loop[1] and "Start-Sleep" in loop[1]


def test_start_logs_output_to_a_file():
    assert re.search(r"manage\.py serve >> logs\\web\.log 2>&1", script("start.ps1"))


# --- install.ps1 --------------------------------------------------------------------

def test_install_needs_administrator_rights():
    first = (WIN / "install.ps1").read_text(encoding="utf-8").splitlines()[0]
    assert first == "#Requires -RunAsAdministrator"


def test_install_stops_on_errors():
    assert '$ErrorActionPreference = "Stop"' in script("install.ps1")


def test_install_never_leaves_the_placeholder_secret_key():
    text = script("install.ps1")
    assert "secrets.token_urlsafe(50)" in text
    assert "SECRET_KEY='change-me'" in text      # the value it replaces


def test_web_task_starts_at_boot_as_network_service():
    text = script("install.ps1")
    task = re.search(r'Register-ScheduledTask -TaskName "AfaqERP Web"[^\n]*', text)
    assert task and "-Trigger $atBoot" in task[0] and "-Principal $service" in task[0]
    assert "$atBoot = New-ScheduledTaskTrigger -AtStartup" in text
    assert re.search(r'\$service = New-ScheduledTaskPrincipal -UserId "NT AUTHORITY\\NETWORK SERVICE" '
                     r'-LogonType ServiceAccount', text)
    assert "start.ps1" in text


def test_web_task_has_no_time_limit():
    """Task Scheduler stops tasks after 72 hours unless told otherwise."""
    assert "-ExecutionTimeLimit ([TimeSpan]::Zero)" in script("install.ps1")


def test_backup_task_runs_nightly():
    text = script("install.ps1")
    task = re.search(r'Register-ScheduledTask -TaskName "AfaqERP Backup"[^\n]*', text)
    assert task and "-Trigger $nightly" in task[0] and "-Principal $service" in task[0]
    assert "$nightly = New-ScheduledTaskTrigger -Daily -At 2:00am" in text
    assert re.search(r'-Argument "manage\.py backup"', text)


def test_zatca_task_retries_unsent_invoices_every_hour():
    text = script("install.ps1")
    task = re.search(r'Register-ScheduledTask -TaskName "AfaqERP ZATCA"[^\n]*', text)
    assert task and "-Trigger $hourly" in task[0] and "-Principal $service" in task[0]
    assert "-RepetitionInterval (New-TimeSpan -Hours 1)" in text
    assert re.search(r'-Argument "manage\.py zatca_send_pending"', text)


def test_firewall_opens_the_port_only_to_the_office_network():
    rule = re.search(r"New-NetFirewallRule[^\n]*", script("install.ps1"))
    assert rule
    assert "-Direction Inbound" in rule[0] and "-Protocol TCP" in rule[0]
    assert "-LocalPort $port" in rule[0]
    assert "-RemoteAddress LocalSubnet" in rule[0]


def test_service_account_can_write_only_its_data_folders():
    text = script("install.ps1")
    grant = re.search(r'Invoke-Native "icacls" @\(\$dir, "/grant", "\*S-1-5-20:\(OI\)\(CI\)M"', text)
    assert grant
    folders = re.search(r"foreach \(\$dir in @\(([^)]*)\)\)", text)
    assert folders
    for name in ("logs", "media", "backups_data", "staticfiles"):
        assert f'"{name}"' in folders[1]
    assert '"."' not in folders[1]           # never the code itself


def test_database_password_is_not_put_on_the_command_line():
    text = script("install.ps1")
    assert "$env:PGPASSWORD" in text
    assert "Remove-Item Env:PGPASSWORD" in text


# --- update.ps1 ---------------------------------------------------------------------

def test_update_pulls_installs_and_restarts():
    text = script("update.ps1")
    pull = text.index('Invoke-Native "git" @("pull", "--ff-only")')
    pip = text.index('@("-m", "pip", "install", "-r", "requirements.txt")')
    start = text.index('Start-ScheduledTask -TaskName "AfaqERP Web"')
    assert pull < pip < start


def test_update_creates_the_hourly_zatca_task_after_the_new_code():
    """Servers installed before the ZATCA task existed get it from the next update (no manual step)."""
    text = script("update.ps1")
    task = re.search(r'Register-ScheduledTask -TaskName "AfaqERP ZATCA"[^\n]*', text)
    assert task and "-Trigger $hourly" in task[0] and "-Principal $service" in task[0] and "-Force" in task[0]
    assert "-RepetitionInterval (New-TimeSpan -Hours 1)" in text
    assert re.search(r'-Argument "manage\.py zatca_send_pending"', text)
    assert re.search(r'New-ScheduledTaskPrincipal -UserId "NT AUTHORITY\\NETWORK SERVICE"', text)
    assert text.index('"pull", "--ff-only"') < task.start()


def test_update_ends_by_showing_whether_zatca_is_paused():
    text = script("update.ps1")
    assert re.search(r'& \$Py manage\.py zatca_unit', text)
    assert text.index('Start-ScheduledTask -TaskName "AfaqERP Web"') < text.index("manage.py zatca_unit")


def test_update_also_stops_the_old_python_server():
    """Stopping the task does not always end the Python child that holds the port."""
    assert "*manage.py serve*" in script("update.ps1")


# --- logging ------------------------------------------------------------------------

def test_server_errors_are_written_to_the_log():
    """Without this a 500 on the server leaves no trace (DEBUG=False hides the console)."""
    request_logger = logging.getLogger("django.request")
    handlers = [h for h in logging.getLogger("django").handlers + request_logger.handlers
                if isinstance(h, logging.StreamHandler) and not getattr(h, "filters", None)]
    assert handlers, "no unfiltered console handler for django errors"
    assert logging.getLogger("django").getEffectiveLevel() <= logging.WARNING


def test_install_guide_exists_and_covers_the_tasks():
    guide = (ROOT / "docs" / "INSTALL-WINDOWS.md").read_text(encoding="utf-8")
    for needed in ("install.ps1", "update.ps1", "AfaqERP Web", "AfaqERP Backup",
                   "ALLOWED_HOSTS", "PG_BIN_DIR", "createsuperuser"):
        assert needed in guide


# --- backup before every update (backup disk on the host's D: drive) ----------------

def test_update_takes_a_backup_before_changing_anything():
    text = script("update.ps1")
    backup = text.index('Invoke-Native $Py @("manage.py", "backup")')
    assert backup < text.index('Invoke-Native "git" @("pull", "--ff-only")')
    assert backup < text.index('@("-m", "pip", "install", "-r", "requirements.txt")')


def test_update_stops_if_the_backup_fails():
    """Invoke-Native throws on a non-zero exit and the script stops on errors."""
    text = script("update.ps1")
    assert '$ErrorActionPreference = "Stop"' in text
    assert 'if ($LASTEXITCODE -ne 0) { throw' in text


def test_update_lets_the_nightly_task_write_the_backup_folder():
    """BACKUP_DIR may be a new disk (E:): the NETWORK SERVICE task needs write access there."""
    text = script("update.ps1")
    assert re.search(r'\$backupDir = Get-Setting \$settings "BACKUP_DIR"', text)
    assert re.search(r'Invoke-Native "icacls" @\(\$backupDir, "/grant", "\*S-1-5-20:\(OI\)\(CI\)M"', text)
    assert text.index("icacls") < text.index('@("manage.py", "backup")')


def test_guide_explains_the_backup_disk_on_the_host_d_drive():
    guide = (ROOT / "docs" / "INSTALL-WINDOWS.md").read_text(encoding="utf-8")
    for needed in (r"D:\Afaq ERP Backups", "Name: `AFAQ-ERP-Backups.vhdx`", "BACKUP_DIR=E:/Afaq ERP Backups",
                   "PartitionStyle -eq RAW"):
        assert needed in guide
