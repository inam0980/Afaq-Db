<!-- TokenCap v1.6 Savings: baseline 342,273 tok → actual 61,527 tok (82% saved) -->
# AI ENTRY POINT

This repository has been indexed by TokenCap.

Before analyzing files, read:

.tokencap/PROJECT.md

For a task, run `tokencap ask "<task>"`; the pack is written to .tokencap/context.md.

Do not rediscover the repository from scratch.

---

# TokenCap Snapshot

| Field | Value |
| --- | --- |
| Generated | 2026-12-15T10:41:28.897Z |
| Workspace | a:\Afaq Db |
| Profile | balanced |
| Selected files | 90 |
| Source bytes | 219986 |
| Estimated source tokens | 53819 |

## Read First

This file is a compressed coding-session handoff. Read it before editing, then inspect the referenced files directly. Prefer the live repository over this snapshot when there is a conflict.

## TokenCap Intelligence Files

- TOKENCAP_GRAPH.md — Project dependency and architecture graph *(JS/TS projects only)*
- TOKENCAP_MEMORY.md — Developer notes, current task, constraints, and context memory

## Handoff Summary

| Field | Value |
| --- | --- |
| Read order | README.md > requirements.txt > backups/tests/__init__.py > backups/tests/conftest.py > backups/tests/mutations.py |
| Primary anchors | README.md, requirements.txt, backups/tests/__init__.py |
| Changed files | 0 |
| TODO notes | 0 |
| File budget used | 100% |
| Source budget used | 100% |
| Token estimate | 53819 |
| Contents mode | enabled |

## Handoff Guidelines

- Preserve user changes; avoid reverting unrelated work.
- Start with changed files and files marked `high-signal` in the manifest.
- Treat the Git diff as intent and verify changes in source files.
- Update this snapshot after meaningful edits or before handing off.

## Git Snapshot

| Field | Value |
| --- | --- |
| Branch | feature/hr-payroll |
| Git root | A:/Afaq Db |

Recent commits:
```text
97a18aa Windows server install without Docker: Waitress serve command, WhiteNoise, install/start/update scripts
e43f57f Work contracts module; ZATCA fixes from live simulation, pending-invoice warning, invoice list pagination
70067e6 ZATCA onboarding and submission: CSR (SDK-identical), API client, compliance samples, reporting/clearance, Send to ZATCA
f4e6587 Company logo on invoices, statements and payslips; seed_demo leave never starts on a weekend
0d78ec9 Match ZATCA SDK: QR tags, signature digests, golden tests from SDK sample; ignore private client files
8be50de Add leave payroll, data import, backups, Docker deployment, loans, ZATCA Phase 2 (offline signing)
a56431c Add leave payroll integration, data import, backups, Docker deployment, loans and advances
36fc3cb Add leave management: Saudi leave types, annual balance, approvals
```

Status:
```text
clean or unavailable
```

## Project Map

```text
backups/
backups/management/
backups/management/commands/
backups/tests/
config/
contracts/
contracts/migrations/
contracts/templates/
contracts/templates/contracts/
contracts/templatetags/
contracts/tests/
core/
core/management/
core/management/commands/
core/migrations/
core/templates/
core/templates/core/
core/templatetags/
core/tests/
customers/
customers/migrations/
customers/templates/
customers/templates/customers/
customers/tests/
dataimport/
dataimport/templates/
dataimport/templates/dataimport/
dataimport/tests/
deploy/
deploy/windows/
docs/
expenses/
expenses/migrations/
expenses/templates/
expenses/templates/expenses/
expenses/tests/
hr/
hr/migrations/
hr/templates/
hr/templates/hr/
hr/templates/hr/partials/
hr/tests/
invoicing/
invoicing/migrations/
invoicing/templates/
invoicing/templates/invoicing/
invoicing/tests/
jobs/
jobs/migrations/
jobs/templates/
jobs/templates/jobs/
jobs/tests/
leave/
leave/migrations/
leave/templates/
leave/templates/leave/
leave/tests/
loans/
loans/migrations/
loans/templates/
loans/templates/loans/
loans/tests/
payroll/
payroll/migrations/
payroll/templates/
payroll/templates/payroll/
payroll/templates/payroll/partials/
payroll/tests/
security/
security/migrations/
security/tests/
static/
static/css/
templates/
templates/registration/
tools/
tools/tests/
zatca/
zatca/management/
zatca/management/commands/
zatca/migrations/
zatca/templates/
zatca/templates/zatca/
zatca/templatetags/
zatca/tests/
README.md
backups/__init__.py
backups/apps.py
backups/management/__init__.py
backups/management/commands/__init__.py
backups/management/commands/backup.py
backups/management/commands/restore.py
backups/services.py
backups/tests/__init__.py
backups/tests/conftest.py
backups/tests/mutations.py
backups/tests/test_commands.py
backups/tests/test_dashboard.py
backups/tests/test_real_postgres.py
backups/tests/test_services.py
config/__init__.py
config/asgi.py
config/settings.py
config/urls.py
config/wsgi.py
conftest.py
contracts/__init__.py
contracts/admin.py
contracts/apps.py
contracts/default_clauses.py
contracts/forms.py
contracts/migrations/0001_initial.py
contracts/migrations/0002_default_clauses.py
contracts/migrations/__init__.py
contracts/models.py
contracts/services.py
contracts/templates/contracts/contract_detail.html
contracts/templates/contracts/contract_form.html
contracts/templates/contracts/contract_list.html
contracts/templates/contracts/contract_print.html
contracts/templatetags/__init__.py
contracts/templatetags/contract_tags.py
contracts/tests/__init__.py
contracts/tests/factories.py
contracts/tests/mutations.py
contracts/tests/test_contracts.py
contracts/tests/test_views.py
contracts/urls.py
contracts/views.py
core/__init__.py
core/admin.py
core/apps.py
core/context_processors.py
core/health.py
core/management/__init__.py
core/management/commands/__init__.py
core/management/commands/seed_demo.py
core/management/commands/serve.py
core/migrations/__init__.py
core/models.py
core/money.py
core/templates/core/dashboard.html
core/templatetags/__init__.py
core/templatetags/ui.py
core/tests/__init__.py
core/tests/mutations.py
core/tests/test_dashboard.py
core/tests/test_deployment.py
core/tests/test_health_integration.py
core/tests/test_health_unit.py
core/tests/test_i18n.py
core/tests/test_layout.py
core/tests/test_money.py
core/tests/test_seed_demo.py
core/tests/test_serve.py
core/tests/test_settings.py
core/tests/test_ui_tags.py
core/tests/test_validators.py
core/tests/test_windows_deploy.py
core/urls.py
core/validators.py
core/views.py
customers/__init__.py
customers/admin.py
customers/apps.py
customers/forms.py
customers/migrations/0001_initial.py
customers/migrations/__init__.py
customers/models.py
customers/templates/customers/customer_detail.html
customers/templates/customers/customer_form.html
customers/templates/customers/customer_list.html
customers/tests/__init__.py
customers/tests/factories.py
customers/tests/mutations.py
customers/tests/test_models.py
customers/tests/test_views.py
customers/urls.py
customers/views.py
dataimport/__init__.py
dataimport/apps.py
dataimport/forms.py
dataimport/importers.py
dataimport/reading.py
dataimport/templates/dataimport/index.html
dataimport/templates/dataimport/upload.html
dataimport/tests/__init__.py
dataimport/tests/helpers.py
dataimport/tests/mutations.py
dataimport/tests/test_importers.py
dataimport/tests/test_reading.py
dataimport/tests/test_views.py
dataimport/urls.py
dataimport/views.py
deploy/entrypoint.sh
deploy/windows/install.ps1
deploy/windows/start.ps1
deploy/windows/update.ps1
docker-compose.yml
docs/INSTALL-WINDOWS.md
docs/INSTALL.md
expenses/__init__.py
expenses/admin.py
expenses/apps.py
expenses/forms.py
expenses/migrations/0001_initial.py
expenses/migrations/0002_sequence_and_categories.py
expenses/migrations/0003_expense_job_historicalexpense_job.py
expenses/migrations/__init__.py
expenses/models.py
expenses/services.py
expenses/templates/expenses/expense_detail.html
expenses/templates/expenses/expense_form.html
expenses/templates/expenses/expense_list.html
expenses/templates/expenses/not_editable.html
expenses/tests/__init__.py
expenses/tests/factories.py
expenses/tests/mutations.py
expenses/tests/test_models.py
expenses/tests/test_services.py
... 235 more entries omitted
```

## File Manifest

| File | Bytes | Score | Why |
| --- | ---: | ---: | --- |
| README.md | 10 | 105 | project-metadata, high-signal-doc |
| requirements.txt | 526 | 70 | project-metadata |
| backups/tests/__init__.py | 0 | 18 | test |
| backups/tests/conftest.py | 1280 | 18 | test |
| backups/tests/mutations.py | 5011 | 18 | test |
| backups/tests/test_commands.py | 3684 | 18 | test |
| backups/tests/test_dashboard.py | 1268 | 18 | test |
| backups/tests/test_real_postgres.py | 2024 | 18 | test |
| backups/tests/test_services.py | 8973 | 18 | test |
| contracts/tests/__init__.py | 0 | 18 | test |
| contracts/tests/factories.py | 1168 | 18 | test |
| contracts/tests/mutations.py | 8163 | 18 | test |
| contracts/tests/test_contracts.py | 11436 | 18 | test |
| contracts/tests/test_views.py | 11153 | 18 | test |
| core/tests/__init__.py | 0 | 18 | test |
| core/tests/test_dashboard.py | 3727 | 18 | test |
| core/tests/test_deployment.py | 3626 | 18 | test |
| core/tests/test_health_integration.py | 1094 | 18 | test |
| core/tests/test_health_unit.py | 1056 | 18 | test |
| core/tests/test_i18n.py | 5431 | 18 | test |
| core/tests/test_layout.py | 3992 | 18 | test |
| core/tests/test_money.py | 433 | 18 | test |
| core/tests/test_serve.py | 4903 | 18 | test |
| core/tests/test_settings.py | 927 | 18 | test |
| core/tests/test_ui_tags.py | 2816 | 18 | test |
| core/tests/test_validators.py | 909 | 18 | test |
| core/tests/test_windows_deploy.py | 6121 | 18 | test |
| customers/tests/__init__.py | 0 | 18 | test |
| customers/tests/factories.py | 610 | 18 | test |
| customers/tests/mutations.py | 2043 | 18 | test |
| customers/tests/test_models.py | 2534 | 18 | test |
| customers/tests/test_views.py | 2959 | 18 | test |
| dataimport/tests/__init__.py | 0 | 18 | test |
| dataimport/tests/helpers.py | 1655 | 18 | test |
| dataimport/tests/mutations.py | 7097 | 18 | test |
| dataimport/tests/test_importers.py | 9704 | 18 | test |
| dataimport/tests/test_reading.py | 3856 | 18 | test |
| dataimport/tests/test_views.py | 5910 | 18 | test |
| expenses/tests/__init__.py | 0 | 18 | test |
| expenses/tests/factories.py | 1357 | 18 | test |
| expenses/tests/mutations.py | 5778 | 18 | test |
| expenses/tests/test_models.py | 4207 | 18 | test |
| expenses/tests/test_services.py | 2808 | 18 | test |
| expenses/tests/test_validators.py | 2425 | 18 | test |
| expenses/tests/test_views.py | 10200 | 18 | test |
| hr/tests/__init__.py | 0 | 18 | test |
| hr/tests/factories.py | 1551 | 18 | test |
| hr/tests/mutations.py | 5699 | 18 | test |
| hr/tests/test_forms.py | 980 | 18 | test |
| hr/tests/test_models.py | 6176 | 18 | test |
| hr/tests/test_validators.py | 2476 | 18 | test |
| hr/tests/test_views.py | 9868 | 18 | test |
| invoicing/tests/__init__.py | 0 | 18 | test |
| invoicing/tests/factories.py | 1730 | 18 | test |
| invoicing/tests/test_credit_notes.py | 4891 | 18 | test |
| invoicing/tests/test_from_job.py | 2916 | 18 | test |
| invoicing/tests/test_models.py | 6484 | 18 | test |
| invoicing/tests/test_payments.py | 4131 | 18 | test |
| invoicing/tests/test_receivables.py | 5741 | 18 | test |
| invoicing/tests/test_vat_return.py | 6848 | 18 | test |
| invoicing/tests/test_vat_views.py | 2361 | 18 | test |
| invoicing/tests/test_zatca.py | 1981 | 18 | test |
| jobs/tests/__init__.py | 0 | 18 | test |
| jobs/tests/factories.py | 406 | 18 | test |
| leave/tests/__init__.py | 0 | 18 | test |
| leave/tests/factories.py | 883 | 18 | test |
| loans/tests/__init__.py | 0 | 18 | test |
| loans/tests/factories.py | 672 | 18 | test |
| payroll/tests/__init__.py | 0 | 18 | test |
| payroll/tests/factories.py | 690 | 18 | test |
| security/tests/__init__.py | 0 | 18 | test |
| tools/tests/__init__.py | 0 | 18 | test |
| zatca/tests/__init__.py | 0 | 18 | test |
| backups/__init__.py | 0 | 0 | context |
| backups/apps.py | 176 | 0 | context |
| backups/management/__init__.py | 0 | 0 | context |
| backups/management/commands/__init__.py | 0 | 0 | context |
| config/__init__.py | 0 | 0 | context |
| config/asgi.py | 389 | 0 | context |
| contracts/__init__.py | 0 | 0 | context |
| contracts/migrations/__init__.py | 0 | 0 | context |
| contracts/templatetags/__init__.py | 0 | 0 | context |
| core/__init__.py | 0 | 0 | context |
| core/admin.py | 63 | 0 | context |
| core/management/__init__.py | 0 | 0 | context |
| core/management/commands/__init__.py | 0 | 0 | context |
| core/migrations/__init__.py | 0 | 0 | context |
| core/templatetags/__init__.py | 0 | 0 | context |
| customers/__init__.py | 0 | 0 | context |
| customers/migrations/__init__.py | 0 | 0 | context |

## Changed Files

No Git changes found, or this is not a Git repository.

## Git Diff Snippets

No diff available, or Git is unavailable.

## TODO / FIXME / HACK Notes

No TODO/FIXME/HACK notes found in selected files.

## Selected File Context

### README.md

| Field | Value |
| --- | --- |
| Bytes | 10 |
| Score | 105 |
| Why | project-metadata, high-signal-doc |
| Status | Full content |


```markdown
# Afaq-Db
```

### requirements.txt

| Field | Value |
| --- | --- |
| Bytes | 526 |
| Score | 70 |
| Why | project-metadata |
| Status | Full content |


```txt
asgiref==3.13.0
babel==2.18.0
cffi==2.1.1
colorama==0.4.6
coverage==7.17.3
cryptography==49.0.0
django-environ==0.14.0
django-simple-history==3.13.0
Django==6.1.3
et_xmlfile==2.0.0
factory_boy==3.3.3
Faker==40.54.0
gunicorn==26.2.0
hijridate==2.6.0
iniconfig==2.3.1
lxml==6.1.1
openpyxl==3.1.5
packaging==26.3
pluggy==1.7.0
psycopg-binary==3.3.9
psycopg==3.3.9
pycparser==3.12
Pygments==2.21.0
pytest-cov==7.1.0
pytest-django==4.14.0
pytest==9.2.0
qrcode==8.2
sqlparse==0.6.1
tzdata==2026.6
waitress==3.0.2
whitenoise==6.12.0
```

### backups/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### backups/tests/conftest.py

| Field | Value |
| --- | --- |
| Bytes | 1280 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import subprocess
from pathlib import Path

import pytest


class FakePostgres:
    """Stands in for pg_dump / pg_restore: records every call, writes a dump file."""

    def __init__(self):
        self.calls = []
        self.fail = {}           # program -> stderr text

    def __call__(self, args, env=None, **kwargs):
        program = Path(args[0]).stem
        self.calls.append({"program": program, "args": args, "env": env})
        if program in self.fail:
            return subprocess.CompletedProcess(args, 1, "", self.fail[program])
        if program == "pg_dump":
            Path(args[args.index("--file") + 1]).write_bytes(b"PGDMP fake dump")
        return subprocess.CompletedProcess(args, 0, "", "")

    def programs(self):
        return [c["program"] for c in self.calls]


@pytest.fixture(autouse=True)
def isolated_backup_dir(settings, tmp_path):
    settings.BACKUP_DIR = str(tmp_path / "backups")


@pytest.fixture
def fake_pg(monkeypatch, settings, tmp_path):
    bin_dir = tmp_path / "pgbin"
    bin_dir.mkdir()
    for name in ("pg_dump.exe", "pg_restore.exe"):
        (bin_dir / name).write_text("")
    settings.PG_BIN_DIR = str(bin_dir)
    fake = FakePostgres()
    monkeypatch.setattr("backups.services.subprocess.run", fake)
    return fake
```

### backups/tests/mutations.py

| Field | Value |
| --- | --- |
| Bytes | 5011 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Deliberate bugs for tools/break_check.py: (title, file, original, broken)."""

S = "backups/services.py"
BC = "backups/management/commands/backup.py"
RC = "backups/management/commands/restore.py"
CV = "core/views.py"

MUTATIONS = [
    # --- tools / connection ---
    ("PG_BIN_DIR ignored", S, "    if settings.PG_BIN_DIR:", "    if False:"),
    ("Linux tool name without .exe not found", S,
     "        for candidate in (Path(settings.PG_BIN_DIR) / name, Path(settings.PG_BIN_DIR) / f\"{name}.exe\"):",
     "        for candidate in (Path(settings.PG_BIN_DIR) / f\"{name}.exe\",):"),
    ("Missing tool not reported", S, "        if found:\n            return found", "        return found"),
    ("Blank settings passed as empty args", S, "        if db.get(key):\n            args +=", "        if True:\n            args +="),
    ("Password not passed", S, '        env["PGPASSWORD"] = _db()["PASSWORD"]', "        pass"),
    ("Failures ignored", S, "    if result.returncode != 0:", "    if False:"),
    ("Error text lost", S, '        raise BackupError(f"{program} failed: {(result.stderr or result.stdout).strip()}")',
     '        raise BackupError(f"{program} failed")'),
    # --- create ---
    ("Plain SQL dump instead of custom format", S, '"--format=custom", "--no-owner",\n              "--file"',
     '"--no-owner",\n              "--file"'),
    ("Dump not verified", S, '        _run([pg_tool("pg_restore"), "--list", str(partial)])', "        pass"),
    ("Partial file left after failure", S, "        partial.unlink(missing_ok=True)\n        raise", "        raise"),
    ("UTC timestamp", S, "    stamp = timezone.localtime(now or timezone.now()).strftime(STAMP_FORMAT)",
     "    stamp = (now or timezone.now()).strftime(STAMP_FORMAT)"),
    ("Media never included", S,
     '        media = _zip_media(folder / f"{PREFIX}{stamp}-media.zip") if include_media else None',
     "        media = None"),
    ("Media always included", S,
     '        media = _zip_media(folder / f"{PREFIX}{stamp}-media.zip") if include_media else None',
     '        media = _zip_media(folder / f"{PREFIX}{stamp}-media.zip")'),
    ("Absolute paths in media zip", S, "            archive.write(path, path.relative_to(media).as_posix())",
     "            archive.write(path)"),
    ("Empty media zip written", S, "    if not files:\n        return None", "    if False:\n        return None"),
    # --- list / prune ---
    ("Oldest backups listed first", S, "    return sorted(found, key=lambda b: b.stamp, reverse=True)",
     "    return sorted(found, key=lambda b: b.stamp)"),
    ("Prune keeps one too many", S, "    removed = list_backups()[keep:]", "    removed = list_backups()[keep + 1:]"),
    ("Prune can delete everything", S, "    if keep < 1:\n        raise BackupError", "    if False:\n        raise BackupError"),
    ("Pruned media zips left behind", S, "        if backup.media:\n            backup.media.unlink()",
     "        if False:\n            backup.media.unlink()"),
    ("Never overdue", S, "    if latest is None:\n        return True", "    if latest is None:\n        return False"),
    ("Warning window ignored", S,
     "    return (now or timezone.now()) - latest.created > dt.timedelta(hours=settings.BACKUP_WARN_HOURS)",
     "    return False"),
    # --- restore ---
    ("Restore without --clean", S, '"--clean", "--if-exists", "--no-owner",\n          "--single-transaction"',
     '"--if-exists", "--no-owner",\n          "--single-transaction"'),
    ("Restore not in one transaction", S, '"--no-owner",\n          "--single-transaction", "--dbname"',
     '"--no-owner",\n          "--dbname"'),
    ("Media not restored", S, "    if include_media and backup.media:\n        _extract_media",
     "    if False:\n        _extract_media"),
    ("Zip slip allowed", S, "            if not target.is_relative_to(media):", "            if False:"),
    ("Backup outside folder not found", S, "    if match and path.is_file():", "    if False:"),
    # --- commands ---
    ("Failure not logged", BC, '            self._log(f"FAILED {exc}")\n', ""),
    ("Old backups never pruned", BC, "            removed = prune(keep)", "            removed = []"),
    ("--list makes a backup", BC, "                self.stdout.write(f\"{b.stamp}  {_size(b.size):>10}  {b.dump.name}{media}\")\n            return",
     "                self.stdout.write(f\"{b.stamp}  {_size(b.size):>10}  {b.dump.name}{media}\")"),
    ("Restore without --yes", RC, "            if not yes:", "            if False:"),
    ("No safety backup before restore", RC, "            if not no_safety_backup:", "            if False:"),
    ("Restore errors crash", RC, "        except BackupError as exc:", "        except KeyError as exc:"),
    # --- dashboard ---
    ("Backup warning hidden", CV, "    if user.is_staff and backup_overdue():", "    if False:"),
    ("Backup warning for everyone", CV, "    if user.is_staff and backup_overdue():", "    if backup_overdue():"),
]
```

### backups/tests/test_commands.py

| Field | Value |
| --- | --- |
| Bytes | 3684 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: the backup / restore management commands (PostgreSQL faked)."""

import datetime as dt
from io import StringIO
from pathlib import Path

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError
from django.utils import timezone

from backups import services

pytestmark = pytest.mark.django_db


def run(*args):
    out = StringIO()
    call_command(*args, stdout=out)
    return out.getvalue()


def test_backup_command_saves_and_logs(fake_pg, settings):
    output = run("backup")
    (backup,) = services.list_backups()
    assert f"Backup saved: {backup.dump}" in output
    log = (Path(settings.BACKUP_DIR) / "backup.log").read_text(encoding="utf-8")
    assert f"OK {backup.dump.name}" in log


def test_backup_command_reports_media(fake_pg, settings):
    (Path(settings.MEDIA_ROOT) / "a.txt").parent.mkdir(parents=True, exist_ok=True)
    (Path(settings.MEDIA_ROOT) / "a.txt").write_text("A")
    assert "Uploaded files:" in run("backup")
    assert "Uploaded files:" not in run("backup", "--no-media")


def test_backup_command_prunes(fake_pg, settings):
    start = timezone.make_aware(dt.datetime(2026, 11, 1, 2, 0))
    for day in range(4):
        services.create_backup(now=start + dt.timedelta(days=day))
    output = run("backup", "--keep", "2")
    assert "Removed 3 old backup(s)." in output
    assert len(services.list_backups()) == 2


def test_backup_default_keep_from_settings(fake_pg, settings):
    settings.BACKUP_KEEP = 1
    services.create_backup(now=timezone.make_aware(dt.datetime(2026, 11, 1, 2, 0)))
    run("backup")
    assert len(services.list_backups()) == 1


def test_backup_failure_is_a_command_error_and_logged(fake_pg, settings):
    fake_pg.fail["pg_dump"] = "password authentication failed"
    with pytest.raises(CommandError, match="password authentication failed"):
        run("backup")
    log = (Path(settings.BACKUP_DIR) / "backup.log").read_text(encoding="utf-8")
    assert "FAILED pg_dump failed: password authentication failed" in log


def test_backup_list(fake_pg):
    assert "No backups yet." in run("backup", "--list")
    services.create_backup(now=timezone.make_aware(dt.datetime(2026, 11, 1, 2, 0)))
    output = run("backup", "--list")
    assert "20261101-020000" in output and "afaq-20261101-020000.dump" in output
    assert len(services.list_backups()) == 1          # --list does not back up


def test_restore_needs_yes(fake_pg):
    backup = services.create_backup(now=timezone.make_aware(dt.datetime(2026, 11, 1, 2, 0)))
    fake_pg.calls.clear()
    with pytest.raises(CommandError, match="--yes"):
        run("restore", backup.stamp)
    assert fake_pg.calls == []


def test_restore_takes_a_safety_backup_first(fake_pg):
    backup = services.create_backup(now=timezone.make_aware(dt.datetime(2026, 11, 1, 2, 0)))
    fake_pg.calls.clear()
    output = run("restore", backup.stamp, "--yes")
    assert fake_pg.programs() == ["pg_dump", "pg_restore", "pg_restore"]
    assert "--clean" in fake_pg.calls[-1]["args"]
    assert "Safety backup of the current data:" in output
    assert f"Restored backup {backup.stamp}." in output
    assert len(services.list_backups()) == 2


def test_restore_without_safety_backup(fake_pg):
    backup = services.create_backup(now=timezone.make_aware(dt.datetime(2026, 11, 1, 2, 0)))
    fake_pg.calls.clear()
    run("restore", backup.stamp, "--yes", "--no-safety-backup", "--no-media")
    assert fake_pg.programs() == ["pg_restore"]


def test_restore_unknown_backup(fake_pg):
    with pytest.raises(CommandError, match="No backup called"):
        run("restore", "20990101-000000", "--yes")
```

### backups/tests/test_dashboard.py

| Field | Value |
| --- | --- |
| Bytes | 1268 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration: the dashboard warns administrators when backups stop running."""

import datetime as dt

import pytest
from django.urls import reverse
from django.utils import timezone

from backups import services

pytestmark = pytest.mark.django_db

HOME = reverse("home")


@pytest.fixture
def staff_client(client, django_user_model):
    user = django_user_model.objects.create_user("boss", password="x", is_staff=True)
    client.force_login(user)
    return client


def test_staff_warned_when_never_backed_up(staff_client):
    html = staff_client.get(HOME).content.decode()
    assert "No backup has been made yet" in html


def test_staff_warned_when_backup_is_old(staff_client, fake_pg, settings):
    settings.BACKUP_WARN_HOURS = 36
    services.create_backup(now=timezone.now() - dt.timedelta(days=3))
    html = staff_client.get(HOME).content.decode()
    assert "The last backup is" in html and "No backup has been made yet" not in html


def test_no_warning_with_a_fresh_backup(staff_client, fake_pg):
    services.create_backup()
    html = staff_client.get(HOME).content.decode()
    assert "backup-warning" not in html


def test_ordinary_users_never_see_it(viewer_client):
    assert "backup-warning" not in viewer_client.get(HOME).content.decode()
```

### backups/tests/test_real_postgres.py

| Field | Value |
| --- | --- |
| Bytes | 2024 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""End-to-end: a real pg_dump / pg_restore round trip.

Runs against a throw-away scratch database, never the Django test database:
a transactional test there would leave it flushed (data-migration rows such
as GOSI rates gone) for every later run that uses --reuse-db.
Skipped where the PostgreSQL client tools are not installed."""

import uuid

import psycopg
import pytest
from django.db import connections

from backups import services


def _tools_available():
    try:
        services.pg_tool("pg_dump")
        services.pg_tool("pg_restore")
    except services.BackupError:
        return False
    return True


def _connect(db, dbname):
    return psycopg.connect(host=db["HOST"] or None, port=db["PORT"] or None, user=db["USER"],
                           password=db["PASSWORD"], dbname=dbname, autocommit=True)


@pytest.fixture
def scratch_db(monkeypatch):
    db = dict(connections["default"].settings_dict)
    name = f"afaq_backup_test_{uuid.uuid4().hex[:8]}"
    with _connect(db, "postgres") as admin:
        admin.execute(f'CREATE DATABASE "{name}"')
    monkeypatch.setattr(services, "_db", lambda: dict(db, NAME=name))
    try:
        with _connect(db, name) as conn:
            yield conn
    finally:
        with _connect(db, "postgres") as admin:
            admin.execute(f'DROP DATABASE IF EXISTS "{name}" WITH (FORCE)')


def rows(conn):
    return [r[0] for r in conn.execute("SELECT note FROM notes ORDER BY note").fetchall()]


def test_backup_then_restore_brings_data_back(scratch_db):
    if not _tools_available():
        pytest.skip("PostgreSQL client tools not installed")
    scratch_db.execute("CREATE TABLE notes (note text)")
    scratch_db.execute("INSERT INTO notes VALUES ('before backup')")
    backup = services.create_backup()
    assert backup.dump.stat().st_size > 100

    scratch_db.execute("DELETE FROM notes")
    scratch_db.execute("INSERT INTO notes VALUES ('after backup')")
    services.restore_backup(backup)

    assert rows(scratch_db) == ["before backup"]
```

### backups/tests/test_services.py

| Field | Value |
| --- | --- |
| Bytes | 8973 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: backup files, verification, retention, restore — PostgreSQL faked."""

import datetime as dt
import zipfile
from pathlib import Path

import pytest
from django.db import connections
from django.utils import timezone

from backups import services
from backups.services import BackupError

pytestmark = pytest.mark.django_db

NOW = timezone.make_aware(dt.datetime(2026, 11, 25, 2, 0, 0))


def make_media(settings, files):
    for name, data in files.items():
        path = Path(settings.MEDIA_ROOT) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def test_backup_creates_a_verified_dump(fake_pg, settings):
    backup = services.create_backup(now=NOW)
    assert backup.dump == Path(settings.BACKUP_DIR) / "afaq-20261125-020000.dump"
    assert backup.dump.read_bytes() == b"PGDMP fake dump"
    assert fake_pg.programs() == ["pg_dump", "pg_restore"]
    dump_args = fake_pg.calls[0]["args"]
    assert "--format=custom" in dump_args and "--no-owner" in dump_args
    assert dump_args[-1] == connections["default"].settings_dict["NAME"]      # the test database
    assert fake_pg.calls[1]["args"][1:] == ["--list", str(backup.dump) + ".part"]
    assert not list(Path(settings.BACKUP_DIR).glob("*.part"))


def test_timestamp_is_riyadh_local_time(fake_pg):
    utc = dt.datetime(2026, 11, 24, 23, 30, tzinfo=dt.UTC)      # 02:30 in Riyadh
    assert services.create_backup(now=utc).stamp == "20261125-023000"


def test_password_goes_in_environment_not_arguments(fake_pg, settings):
    db = connections["default"].settings_dict
    services.create_backup(now=NOW)
    call = fake_pg.calls[0]
    assert call["env"]["PGPASSWORD"] == db["PASSWORD"]
    assert db["PASSWORD"] not in call["args"]
    assert call["args"][call["args"].index("--username") + 1] == db["USER"]
    assert call["args"][call["args"].index("--host") + 1] == db["HOST"]


def test_blank_connection_settings_are_left_out(fake_pg, monkeypatch):
    db = dict(connections["default"].settings_dict, HOST="", PORT="", PASSWORD="")
    monkeypatch.setattr(services, "_db", lambda: db)
    monkeypatch.delenv("PGPASSWORD", raising=False)
    services.create_backup(now=NOW)
    args, env = fake_pg.calls[0]["args"], fake_pg.calls[0]["env"]
    assert "--host" not in args and "--port" not in args and "PGPASSWORD" not in env


def test_failed_dump_leaves_no_file(fake_pg, settings):
    fake_pg.fail["pg_dump"] = "connection refused"
    with pytest.raises(BackupError, match="pg_dump failed: connection refused"):
        services.create_backup(now=NOW)
    assert not list(Path(settings.BACKUP_DIR).iterdir())


def test_unreadable_dump_is_not_kept(fake_pg, settings):
    fake_pg.fail["pg_restore"] = "input file appears to be corrupt"
    with pytest.raises(BackupError, match="pg_restore failed"):
        services.create_backup(now=NOW)
    assert services.list_backups() == []
    assert not list(Path(settings.BACKUP_DIR).iterdir())


def test_media_is_zipped_alongside(fake_pg, settings):
    make_media(settings, {"receipts/a.pdf": b"A", "leave/2026/b.jpg": b"B"})
    backup = services.create_backup(now=NOW)
    assert backup.media.name == "afaq-20261125-020000-media.zip"
    with zipfile.ZipFile(backup.media) as archive:
        assert sorted(archive.namelist()) == ["leave/2026/b.jpg", "receipts/a.pdf"]
    assert backup.size == backup.dump.stat().st_size + backup.media.stat().st_size


def test_no_media_zip_without_uploads_or_when_skipped(fake_pg, settings):
    assert services.create_backup(now=NOW).media is None
    make_media(settings, {"a.txt": b"A"})
    assert services.create_backup(now=NOW + dt.timedelta(seconds=1), include_media=False).media is None


def test_missing_pg_tools(settings, monkeypatch, tmp_path):
    settings.PG_BIN_DIR = str(tmp_path)
    with pytest.raises(BackupError, match="pg_dump not found"):
        services.pg_tool("pg_dump")
    settings.PG_BIN_DIR = ""
    monkeypatch.setattr(services.shutil, "which", lambda name: None)
    with pytest.raises(BackupError, match="PG_BIN_DIR"):
        services.pg_tool("pg_restore")
    monkeypatch.setattr(services.shutil, "which", lambda name: f"/usr/bin/{name}")
    assert services.pg_tool("pg_restore") == "/usr/bin/pg_restore"


def test_pg_tool_without_exe_suffix(settings, tmp_path):
    (tmp_path / "pg_dump").write_text("")                    # Linux
    settings.PG_BIN_DIR = str(tmp_path)
    assert services.pg_tool("pg_dump") == str(tmp_path / "pg_dump")


def test_list_and_prune_keep_the_newest(fake_pg, settings):
    make_media(settings, {"a.txt": b"A"})
    for hour in range(5):
        services.create_backup(now=NOW + dt.timedelta(hours=hour))
    (Path(settings.BACKUP_DIR) / "notes.txt").write_text("not a backup")
    stamps = [b.stamp for b in services.list_backups()]
    assert stamps == ["20261125-060000", "20261125-050000", "20261125-040000",
                      "20261125-030000", "20261125-020000"]
    removed = services.prune(keep=2)
    assert [b.stamp for b in removed] == ["20261125-040000", "20261125-030000", "20261125-020000"]
    left = sorted(p.name for p in Path(settings.BACKUP_DIR).iterdir())
    assert left == ["afaq-20261125-050000-media.zip", "afaq-20261125-050000.dump",
                    "afaq-20261125-060000-media.zip", "afaq-20261125-060000.dump", "notes.txt"]


def test_prune_never_deletes_everything(fake_pg):
    services.create_backup(now=NOW)
    with pytest.raises(BackupError):
        services.prune(keep=0)
    assert len(services.list_backups()) == 1


def test_list_without_folder(settings, tmp_path):
    settings.BACKUP_DIR = str(tmp_path / "missing")
    assert services.list_backups() == [] and services.latest_backup() is None


def test_backup_created_time(fake_pg):
    backup = services.create_backup(now=NOW)
    assert services.latest_backup().created == NOW == backup.created


def test_restore_runs_pg_restore_clean_in_one_transaction(fake_pg):
    backup = services.create_backup(now=NOW)
    fake_pg.calls.clear()
    services.restore_backup(backup)
    args = fake_pg.calls[0]["args"]
    assert fake_pg.programs() == ["pg_restore"]
    for flag in ("--clean", "--if-exists", "--single-transaction", "--no-owner"):
        assert flag in args
    assert args[args.index("--dbname") + 1] == connections["default"].settings_dict["NAME"]
    assert args[-1] == str(backup.dump)


def test_restore_brings_back_uploaded_files(fake_pg, settings):
    make_media(settings, {"receipts/a.pdf": b"original"})
    backup = services.create_backup(now=NOW)
    (Path(settings.MEDIA_ROOT) / "receipts/a.pdf").unlink()
    services.restore_backup(backup)
    assert (Path(settings.MEDIA_ROOT) / "receipts/a.pdf").read_bytes() == b"original"


def test_restore_can_skip_media(fake_pg, settings):
    make_media(settings, {"a.txt": b"A"})
    backup = services.create_backup(now=NOW)
    (Path(settings.MEDIA_ROOT) / "a.txt").unlink()
    services.restore_backup(backup, include_media=False)
    assert not (Path(settings.MEDIA_ROOT) / "a.txt").exists()


def test_restore_failure_raises(fake_pg):
    backup = services.create_backup(now=NOW)
    fake_pg.fail["pg_restore"] = "boom"
    with pytest.raises(BackupError, match="boom"):
        services.restore_backup(backup)


def test_media_archive_cannot_write_outside_media(fake_pg, settings, tmp_path):
    backup = services.create_backup(now=NOW)
    evil = backup.dump.with_name("afaq-20261125-020000-media.zip")
    with zipfile.ZipFile(evil, "w") as archive:
        archive.writestr("../../escaped.txt", "x")
    backup = services.find_backup("20261125-020000")
    with pytest.raises(BackupError, match="Unsafe path"):
        services.restore_backup(backup)
    assert not (tmp_path / "escaped.txt").exists()


def test_find_backup_by_stamp_name_or_path(fake_pg, settings, tmp_path):
    backup = services.create_backup(now=NOW)
    assert services.find_backup("20261125-020000").dump == backup.dump
    assert services.find_backup("afaq-20261125-020000.dump").dump == backup.dump
    elsewhere = tmp_path / "usb"
    elsewhere.mkdir()
    copy = elsewhere / "afaq-20261101-020000.dump"
    copy.write_bytes(b"PGDMP")
    found = services.find_backup(str(copy))
    assert (found.stamp, found.dump, found.media) == ("20261101-020000", copy, None)
    (elsewhere / "afaq-20261101-020000-media.zip").write_bytes(b"")
    assert services.find_backup(str(copy)).media is not None
    with pytest.raises(BackupError):
        services.find_backup("nope")
    with pytest.raises(BackupError):
        services.find_backup(str(elsewhere / "afaq-20200101-000000.dump"))


def test_backup_overdue(fake_pg, settings):
    settings.BACKUP_WARN_HOURS = 36
    assert services.backup_overdue(now=NOW)                         # never backed up
    services.create_backup(now=NOW)
    assert not services.backup_overdue(now=NOW + dt.timedelta(hours=36))
    assert services.backup_overdue(now=NOW + dt.timedelta(hours=36, seconds=1))
```

### contracts/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### contracts/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 1168 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import datetime as dt
from decimal import Decimal

import factory
from django.contrib.auth import get_user_model
from django.utils import timezone

from contracts.models import Contract


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = get_user_model()

    username = factory.Sequence(lambda n: f"contract_user{n}")


class ContractFactory(factory.django.DjangoModelFactory):
    """A draft for a candidate who is not in the employee list yet."""

    class Meta:
        model = Contract

    name_en = "Test Candidate"
    name_ar = "مرشح تجريبي"
    nationality = "IN"
    id_number = factory.Sequence(lambda n: f"27{n:08d}")
    id_expiry = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=900))
    date_of_birth = dt.date(1995, 5, 5)
    position_en = "AC Technician"
    position_ar = "فني تكييف"
    start_date = factory.LazyFunction(timezone.localdate)
    end_date = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=729))
    basic = Decimal("2000")
    transport = Decimal("300")
    housing = Decimal("500")
    created_by = factory.SubFactory(UserFactory)
```

### contracts/tests/mutations.py

| Field | Value |
| --- | --- |
| Bytes | 8163 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Deliberate bugs for tools/break_check.py: (title, file, original, broken)."""

M = "contracts/models.py"
S = "contracts/services.py"
V = "contracts/views.py"
P = "contracts/templates/contracts/contract_print.html"
D = "contracts/templates/contracts/contract_detail.html"

MUTATIONS = [
    # --- rules ---
    ("Wrong ID prefix accepted", M, 'if self.id_number and not self.id_number.startswith("1" if saudi else "2"):', "if False:"),
    ("No identity document needed", M, "if not self.id_number and not self.passport_no:", "if False:"),
    ("Passport alone refused", M, "if not self.id_number and not self.passport_no:", "if not self.id_number:"),
    ("Open-ended for non-Saudi", M, "if self.end_date is None and not saudi:", "if False:"),
    ("Saudi must have an end date", M, "if self.end_date is None and not saudi:", "if self.end_date is None:"),
    ("End before start", M, "if self.end_date and self.end_date <= self.start_date:", "if False:"),
    ("Born after start", M, "if self.date_of_birth and self.date_of_birth >= self.start_date:", "if False:"),
    ("Relative without details", M, "if self.has_relative and not self.relative_details.strip():", "if False:"),
    ("Probation over 180 days", M, "MaxValueValidator(180)", "MaxValueValidator(400)"),
    ("Probation limited to 90 days", M, "MaxValueValidator(180)", "MaxValueValidator(90)"),
    ("Zero basic salary", M, 'min_value=money("0.01")', "min_value=ZERO"),
    ("Total forgets transport", M, "self.basic + self.housing + self.transport + self.other", "self.basic + self.housing + self.other"),
    ("Pending contract editable", M, "in (self.Status.DRAFT, self.Status.REJECTED)", "in (self.Status.DRAFT, self.Status.PENDING)"),
    ("Drafts listed as ending", M, "self.filter(status=Contract.Status.APPROVED,\n                           end_date", "self.filter(\n                           end_date"),
    ("Finished contracts listed as ending", M, "end_date__range=(today, today + dt.timedelta(days=days))", "end_date__lte=today + dt.timedelta(days=days)"),
    ("Search any word", M, 'Q(number__icontains=term) | ', ""),
    # --- wording ---
    ("Inactive clauses printed", S, "ContractClause.objects.filter(is_active=True)", "ContractClause.objects.all()"),
    ("Clause order ignored", S, '.order_by("order", "pk")', '.order_by("pk")'),
    ("Unknown placeholder erased", S, "values.get(m[1], m[0])", 'values.get(m[1], "")'),
    ("Arabic title in English", S, 'with translation.override("ar"):\n            title_ar', 'with translation.override("en"):\n            title_ar'),
    ("Approved wording not frozen", S, "c.clauses, c.issued_on = _render_clauses(c), timezone.localdate()", "c.issued_on = timezone.localdate()"),
    ("Frozen wording ignored", S, "return contract.clauses if contract.clauses is not None else _render_clauses(contract)", "return _render_clauses(contract)"),
    ("Issue date missing", S, "c.clauses, c.issued_on = _render_clauses(c), timezone.localdate()", "c.clauses = _render_clauses(c)"),
    ("Hijri off", S, 'Gregorian.fromdate(date).to_hijri().isoformat()', "date.isoformat()"),
    ("Old salary prefilled", S, "SalaryStructure.objects.current_for(employee, on_date)", "SalaryStructure.objects.filter(employee=employee).last()"),
    # --- workflow ---
    ("Creator approves", S, "if user.pk in (c.created_by_id, c.submitted_by_id):", "if user.pk == c.submitted_by_id:"),
    ("Submitter approves", S, "if user.pk in (c.created_by_id, c.submitted_by_id):", "if user.pk == c.created_by_id:"),
    ("Status not checked", S, "        if current.status not in allowed:", "        if False:"),
    ("Reason optional", S, "    if not note.strip():", "    if False:"),
    ("Invalid draft submitted", S, "        c.full_clean()\n", ""),
    ("Old rejection note kept", S, 'c.decided_by, c.decided_at, c.decision_note = None, None, ""', "pass"),
    ("Overlap by employee missed", S, '("employee", "id_number", "passport_no"):\n        if', '("id_number", "passport_no"):\n        if'),
    ("Overlap by ID missed", S, '("employee", "id_number", "passport_no"):\n        if', '("employee", "passport_no"):\n        if'),
    ("Overlap by passport missed", S, '("employee", "id_number", "passport_no"):\n        if', '("employee", "id_number"):\n        if'),
    ("Empty IDs clash", S, "        if getattr(contract, field):\n            same_person", "        if True:\n            same_person"),
    ("Cancelled contracts block", S, "same_person, status=S.APPROVED", "same_person, status__in=(S.APPROVED, S.CANCELLED)"),
    ("Open-ended overlap missed", S, "Q(end_date__isnull=True) | Q(end_date__gte=contract.start_date)", "Q(end_date__gte=contract.start_date)"),
    ("Earlier contract blocks", S, "Q(end_date__isnull=True) | Q(end_date__gte=contract.start_date)", "Q()"),
    ("Overlap unchecked on submit", S, "        c.full_clean()\n        _check_overlap(c)\n", "        c.full_clean()\n"),
    ("Overlap unchecked on approval", S, "        _check_overlap(c)\n        c.clauses", "        c.clauses"),
    # --- pages ---
    ("List open to all", V, '@permission_required("contracts.view_contract", raise_exception=True)\ndef contract_list', "def contract_list"),
    ("Export open to all", V, '@permission_required("contracts.view_contract", raise_exception=True)\ndef contract_export', "def contract_export"),
    ("Detail open to all", V, '@permission_required("contracts.view_contract", raise_exception=True)\ndef contract_detail', "def contract_detail"),
    ("Print open to all", V, '@permission_required("contracts.view_contract", raise_exception=True)\ndef contract_print', "def contract_print"),
    ("Attachment open to all", V, '@permission_required("contracts.view_contract", raise_exception=True)\ndef attachment_download', "def attachment_download"),
    ("Create open to all", V, '@permission_required("contracts.add_contract", raise_exception=True)\ndef', "def"),
    ("Edit open to all", V, '@permission_required("contracts.change_contract", raise_exception=True)\ndef contract_edit', "def contract_edit"),
    ("Viewer submits", V, '@permission_required("contracts.change_contract", raise_exception=True)\ndef contract_submit', "def contract_submit"),
    ("Viewer attaches", V, '@permission_required("contracts.change_contract", raise_exception=True)\ndef contract_attach', "def contract_attach"),
    ("HR approves", V, '@permission_required("contracts.approve_contract", raise_exception=True)\ndef contract_approve', "def contract_approve"),
    ("HR rejects", V, '@permission_required("contracts.approve_contract", raise_exception=True)\ndef contract_reject', "def contract_reject"),
    ("HR cancels", V, '@permission_required("contracts.approve_contract", raise_exception=True)\ndef contract_cancel', "def contract_cancel"),
    ("Locked contract edited", V, "    if not contract.is_editable:", "    if False:"),
    ("Employee data without permission", V, ' and request.user.has_perm("hr.view_employee")', ""),
    ("Export ignores filters", V, "    qs, _f = _filtered(request)", "    qs = Contract.objects.all()"),
    ("Excel formula injection", V, '                cell.data_type = "s"', "                pass"),
    ("Attachment type unchecked", V, "        attachment.full_clean()\n", ""),
    ("Attachment of another contract", V, "pk=attachment_pk, contract_id=pk)", "pk=attachment_pk)"),
    ("Watermark missing", P, "{% if not is_final %}", "{% if False %}"),
    ("Watermark on final", P, "{% if not is_final %}", "{% if True %}"),
    ("Arabic nationality missing", P, "{{ nationality_ar }}", "{{ nationality_en }}"),
    ("Edit buttons always shown", D, "{% if can_edit %}", "{% if True %}"),
    ("Approve always shown", D, "{% if can_decide %}\n      <form method=\"post\" action=\"{% url 'contracts:approve'", "{% if True %}\n      <form method=\"post\" action=\"{% url 'contracts:approve'"),
    ("Sidebar link for everyone", "templates/base.html", "{% if perms.contracts.view_contract %}", "{% if True %}"),
    ("Admin can add contracts", "contracts/admin.py", "    def has_add_permission(self, request):\n        return False", "    def has_add_permission(self, request):\n        return True"),
]
```

### contracts/tests/test_contracts.py

| Field | Value |
| --- | --- |
| Bytes | 11436 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Work contracts: rules, approval workflow, clause snapshot, prefill and Hijri date."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from contracts import services
from contracts.models import Contract, ContractClause
from contracts.tests.factories import ContractFactory, UserFactory
from hr.tests.factories import EmployeeFactory
from payroll.models import SalaryStructure

pytestmark = pytest.mark.django_db
S = Contract.Status


def approved(**kwargs):
    contract = ContractFactory(**kwargs)
    services.submit(contract, contract.created_by)
    return services.approve(contract, UserFactory())


# --- model rules --------------------------------------------------------------------

def test_number_and_total():
    contract = ContractFactory()
    assert contract.number == f"CON-{contract.pk:05d}"
    assert contract.total == D("2800")
    assert str(contract) == f"{contract.number} - Test Candidate"


@pytest.mark.parametrize("field, changes", [
    ("end_date", {"end_date": dt.date(2020, 1, 1)}),
    ("end_date", {"end_date": None}),                                  # non-Saudi: fixed term only
    ("id_number", {"id_number": "1234567890"}),                        # national ID for an Indian
    ("passport_no", {"id_number": "", "passport_no": ""}),             # no identity document at all
    ("date_of_birth", {"date_of_birth": dt.date(2099, 1, 1)}),
    ("probation_days", {"probation_days": 181}),
    ("basic", {"basic": D("0")}),
    ("relative_details", {"has_relative": True}),
    ("name_ar", {"name_ar": ""}),
    ("position_ar", {"position_ar": ""}),
])
def test_invalid_contracts(field, changes):
    with pytest.raises(ValidationError) as exc:
        ContractFactory.build(created_by=UserFactory(), **changes).full_clean()
    assert field in exc.value.message_dict


def test_valid_variants():
    user = UserFactory()
    ContractFactory.build(created_by=user).full_clean()
    ContractFactory.build(created_by=user, id_number="", passport_no="P123").full_clean()   # still abroad
    ContractFactory.build(created_by=user, nationality="SA", id_number="1234567890", end_date=None).full_clean()
    ContractFactory.build(created_by=user, probation_days=180).full_clean()


# --- prefill ------------------------------------------------------------------------

def test_prefill_from_employee_and_current_salary():
    emp = EmployeeFactory(first_name="Rahul", last_name="Sharma", name_ar="راهول", job_title="Plumber", mobile="0551234567")
    today = timezone.localdate()
    SalaryStructure.objects.create(employee=emp, effective_from=today - dt.timedelta(days=400), basic=D("1800"))
    SalaryStructure.objects.create(employee=emp, effective_from=today - dt.timedelta(days=30), basic=D("2500"),
                                   housing=D("600"), transport=D("250"), other=D("100"))
    data = services.initial_for(emp, today)
    assert (data["name_en"], data["name_ar"], data["position_en"]) == ("Rahul Sharma", "راهول", "Plumber")
    assert data["id_number"] == emp.id_number and data["mobile"] == "0551234567"
    assert (data["basic"], data["housing"], data["transport"], data["other"]) == (D("2500"), D("600"), D("250"), D("100"))
    assert data["employee"] == emp


def test_prefill_without_salary():
    assert "basic" not in services.initial_for(EmployeeFactory(), timezone.localdate())


# --- workflow -----------------------------------------------------------------------

def test_submit_and_approve():
    contract, manager = ContractFactory(), UserFactory()
    services.submit(contract, contract.created_by)
    assert contract.status == S.PENDING and contract.submitted_at
    services.approve(contract, manager)
    assert contract.status == S.APPROVED
    assert contract.decided_by == manager and contract.decided_at
    assert contract.issued_on == timezone.localdate()


def test_creator_and_submitter_cannot_approve():
    contract, submitter = ContractFactory(), UserFactory()
    services.submit(contract, submitter)
    for user in (contract.created_by, submitter):
        with pytest.raises(ValidationError, match="yourself"):
            services.approve(contract, user)
    assert Contract.objects.get().status == S.PENDING


def test_reject_needs_a_reason_and_can_be_resubmitted():
    contract = ContractFactory()
    services.submit(contract, contract.created_by)
    with pytest.raises(ValidationError, match="reason"):
        services.reject(contract, UserFactory(), "  ")
    services.reject(contract, UserFactory(), "Wrong salary")
    assert contract.status == S.REJECTED and contract.decision_note == "Wrong salary" and contract.is_editable
    services.submit(contract, contract.created_by)
    assert contract.status == S.PENDING and contract.decision_note == ""


def test_cancel_needs_a_reason():
    contract = approved()
    with pytest.raises(ValidationError, match="reason"):
        services.cancel(contract, UserFactory(), "")
    services.cancel(contract, UserFactory(), "Candidate withdrew")
    assert contract.status == S.CANCELLED and not contract.is_editable


@pytest.mark.parametrize("action", ["submit", "approve", "reject"])
def test_finished_contracts_cannot_move(action):
    contract, args = approved(), ()
    if action == "reject":
        args = ("note",)
    with pytest.raises(ValidationError, match="not possible"):
        getattr(services, action)(contract, UserFactory(), *args)


def test_cancelled_contract_cannot_be_cancelled_again():
    contract = services.cancel(approved(), UserFactory(), "x")
    with pytest.raises(ValidationError, match="not possible"):
        services.cancel(contract, UserFactory(), "again")


def test_only_draft_and_rejected_are_editable():
    assert [s for s in S.values if Contract(status=s).is_editable] == [S.DRAFT, S.REJECTED]


def test_overlapping_contract_for_the_same_person_is_refused():
    first = approved(id_number="2700000001")
    same = dict(id_number="2700000001")
    overlap = ContractFactory(start_date=first.end_date, end_date=first.end_date + dt.timedelta(days=300), **same)
    with pytest.raises(ValidationError, match=first.number):
        services.submit(overlap, overlap.created_by)
    after = ContractFactory(start_date=first.end_date + dt.timedelta(days=1),
                            end_date=first.end_date + dt.timedelta(days=300), **same)
    services.submit(after, after.created_by)
    services.submit(ContractFactory(), UserFactory())                            # somebody else
    services.cancel(first, UserFactory(), "ended early")
    services.submit(overlap, overlap.created_by)                                 # free again


def test_overlap_by_employee_and_by_passport():
    emp = EmployeeFactory()
    approved(employee=emp, id_number=emp.id_number)
    with pytest.raises(ValidationError, match="CON-"):
        services.submit(ContractFactory(employee=emp, id_number="", passport_no="NEW1"), UserFactory())
    approved(id_number="", passport_no="PX9")
    with pytest.raises(ValidationError, match="CON-"):
        services.submit(ContractFactory(id_number="", passport_no="PX9"), UserFactory())


def test_people_without_iqama_do_not_clash_with_each_other():
    approved(id_number="", passport_no="A1")
    services.submit(ContractFactory(id_number="", passport_no="A2"), UserFactory())


def test_open_ended_contract_blocks_later_ones():
    first = approved(nationality="SA", id_number="1700000001", end_date=None)
    later = ContractFactory(nationality="SA", id_number="1700000001", end_date=None,
                            start_date=first.start_date + dt.timedelta(days=3000))
    with pytest.raises(ValidationError, match=first.number):
        services.submit(later, later.created_by)


def test_overlap_is_checked_again_on_approval():
    a, b = ContractFactory(id_number="2700000009"), ContractFactory(id_number="2700000009")
    services.submit(a, a.created_by)
    services.submit(b, b.created_by)                         # nothing approved yet
    services.approve(a, UserFactory())
    with pytest.raises(ValidationError, match=a.number):
        services.approve(b, UserFactory())


def test_status_filters():
    today = timezone.localdate()
    soon = approved(start_date=today - dt.timedelta(days=700), end_date=today + dt.timedelta(days=60))
    approved(end_date=today + dt.timedelta(days=61))
    approved(start_date=today - dt.timedelta(days=700), end_date=today - dt.timedelta(days=1))      # already over
    ContractFactory(end_date=today + dt.timedelta(days=10))                                       # draft
    assert list(Contract.objects.ending_within(60)) == [soon]
    assert list(Contract.objects.search("technician candidate " + soon.number)) == [soon]


# --- clauses ------------------------------------------------------------------------

def test_default_clauses_are_bilingual_and_installed():
    clauses = ContractClause.objects.all()
    assert clauses.count() >= 20
    assert all(c.text_en.strip() and c.text_ar.strip() for c in clauses)
    assert {c.section for c in clauses} == set(ContractClause.Section.values)


def test_clauses_are_numbered_per_section_and_filled_in():
    ContractClause.objects.all().delete()
    C, Sec = ContractClause.objects.create, ContractClause.Section
    C(section=Sec.SALARY, order=1, text_en="Total {total} SAR, basic {basic}", text_ar="المجموع {total}")
    C(section=Sec.SERVICE, order=2, text_en="second", text_ar="ثاني")
    C(section=Sec.SERVICE, order=1, text_en="Works as {position_en}", text_ar="يعمل {position_ar}")
    C(section=Sec.SERVICE, order=0, text_en="off", text_ar="off", is_active=False)
    sections = services.clauses_for(ContractFactory.build())
    assert [s["no"] for s in sections] == [1, 2]
    assert [(c["no"], c["en"]) for c in sections[0]["clauses"]] == [("1-1", "Works as AC Technician"), ("1-2", "second")]
    assert sections[0]["clauses"][0]["ar"] == "يعمل فني تكييف"
    assert sections[1]["clauses"][0]["en"] == "Total 2,800.00 SAR, basic 2,000.00"
    assert sections[0]["title_en"] == "Service (work)" and sections[0]["title_ar"] == "الخدمة (العمل)"


def test_unknown_braces_and_open_end_are_harmless():
    ContractClause.objects.all().delete()
    ContractClause.objects.create(section="duration", order=1, text_en="{start} to {end} {oops} {", text_ar="x")
    contract = ContractFactory.build(start_date=dt.date(2026, 12, 2), end_date=None)
    assert services.clauses_for(contract)[0]["clauses"][0]["en"] == "02/12/2026 to — {oops} {"


def test_approved_contract_keeps_its_clauses():
    contract = approved()
    before = services.clauses_for(contract)
    ContractClause.objects.update(text_en="changed later")
    contract.refresh_from_db()
    assert services.clauses_for(contract) == before
    assert "changed later" in str(services.clauses_for(ContractFactory()))


def test_hijri_date_matches_the_company_sample():
    assert services.hijri(dt.date(2026, 12, 2)) == "1448/06/22"


def test_invalid_draft_cannot_be_sent():
    contract = ContractFactory()
    Contract.objects.filter(pk=contract.pk).update(end_date=contract.start_date)      # e.g. edited in the database
    with pytest.raises(ValidationError):
        services.submit(contract, contract.created_by)
    assert Contract.objects.get(pk=contract.pk).status == S.DRAFT
```

### contracts/tests/test_views.py

| Field | Value |
| --- | --- |
| Bytes | 11153 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Contract pages: permissions, form, workflow buttons, print preview, attachments and Excel list."""

import datetime as dt
import io

import openpyxl
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from django.utils import timezone

from contracts import services
from contracts.models import Contract
from contracts.tests.factories import ContractFactory, UserFactory
from hr.tests.factories import EmployeeFactory

pytestmark = pytest.mark.django_db
HR = ("view_contract", "add_contract", "change_contract")
S = Contract.Status


def url(name, contract=None, *extra):
    return reverse(f"contracts:{name}", args=[contract.pk, *extra] if contract else [])


def pending(**kwargs):
    return services.submit(ContractFactory(**kwargs), UserFactory())


def approved(**kwargs):
    return services.approve(pending(**kwargs), UserFactory())


def form_data(**changes):
    today = timezone.localdate()
    return {"name_en": "New Person", "name_ar": "شخص جديد", "nationality": "IN", "id_number": "2711111111",
            "date_of_birth": "1990-01-01", "position_en": "Painter", "position_ar": "دهان",
            "start_date": today.isoformat(), "end_date": (today + dt.timedelta(days=700)).isoformat(),
            "probation_days": "90", "basic": "1500", "housing": "0", "transport": "200", "other": "0", **changes}


def test_hr_creates_a_contract_for_a_candidate(client_with_perms):
    client = client_with_perms(*HR)
    response = client.post(url("create"), form_data())
    contract = Contract.objects.get()
    assert response.status_code == 302 and response.url == contract.get_absolute_url()
    assert contract.created_by.username == "custom_user" and contract.status == S.DRAFT and contract.employee is None
    page = client.get(contract.get_absolute_url()).content.decode()
    assert contract.number in page and "New Person" in page and "1,700.00" in page


def test_form_errors_are_shown(client_with_perms):
    page = client_with_perms(*HR).post(url("create"), form_data(name_ar="", end_date="2001-01-01")).content.decode()
    assert "has-error" in page and not Contract.objects.exists()


def test_create_is_prefilled_from_an_employee(client_with_perms):
    emp = EmployeeFactory(first_name="Rahul", last_name="Sharma")
    client = client_with_perms(*HR, "view_employee")
    page = client.get(url("create") + f"?employee={emp.pk}").content.decode()
    assert 'value="Rahul Sharma"' in page and emp.id_number in page
    assert client.get(url("create") + "?employee=abc").status_code == 200
    assert client.get(url("create") + "?employee=999999").status_code == 200
    assert url("create") + f"?employee={emp.pk}" in client.get(emp.get_absolute_url()).content.decode()


def test_employee_prefill_needs_employee_permission(client_with_perms):
    emp = EmployeeFactory(first_name="Hidden", last_name="Person")
    page = client_with_perms(*HR).get(url("create") + f"?employee={emp.pk}").content.decode()
    assert 'value="Hidden Person"' not in page and emp.id_number not in page


def test_edit_only_while_editable(client_with_perms):
    client = client_with_perms(*HR)
    draft = ContractFactory()
    assert client.post(url("edit", draft), form_data(name_en="Edited")).status_code == 302
    draft.refresh_from_db()
    assert draft.name_en == "Edited"
    locked = pending(id_number="2700009999")
    response = client.post(url("edit", locked), form_data(name_en="Hacked", id_number="2700009999"), follow=True)
    locked.refresh_from_db()
    assert locked.name_en != "Hacked"
    assert any(m.level_tag == "error" for m in response.context["messages"])


def test_submit_from_the_page(client_with_perms):
    client, contract = client_with_perms(*HR), ContractFactory()
    assert url("submit", contract) in client.get(contract.get_absolute_url()).content.decode()
    client.post(url("submit", contract))
    contract.refresh_from_db()
    assert contract.status == S.PENDING
    page = client.get(contract.get_absolute_url()).content.decode()
    assert url("approve", contract) not in page and url("submit", contract) not in page


def test_manager_approves_rejects_and_cancels(client_with_perms):
    client = client_with_perms("view_contract", "approve_contract")
    contract = pending()
    assert url("approve", contract) in client.get(contract.get_absolute_url()).content.decode()
    client.post(url("approve", contract))
    contract.refresh_from_db()
    assert contract.status == S.APPROVED
    client.post(url("cancel", contract), {"note": "Withdrawn"})
    contract.refresh_from_db()
    assert contract.status == S.CANCELLED
    other = pending()
    response = client.post(url("reject", other), {"note": ""}, follow=True)
    assert any(m.level_tag == "error" for m in response.context["messages"])
    client.post(url("reject", other), {"note": "Wrong"})
    other.refresh_from_db()
    assert other.status == S.REJECTED


@pytest.mark.parametrize("name", ["approve", "reject", "cancel"])
def test_hr_cannot_decide(client_with_perms, name):
    contract = pending()
    assert client_with_perms(*HR).post(url(name, contract), {"note": "x"}).status_code == 403


@pytest.mark.parametrize("name", ["list", "create", "export"])
def test_pages_need_permission(no_perm_client, name):
    assert no_perm_client.get(url(name)).status_code == 403


@pytest.mark.parametrize("name", ["detail", "edit", "print"])
def test_contract_pages_need_permission(no_perm_client, name):
    assert no_perm_client.get(url(name, ContractFactory())).status_code == 403


@pytest.mark.parametrize("name", ["submit", "attach"])
def test_viewer_cannot_change(client_with_perms, name):
    assert client_with_perms("view_contract").post(url(name, ContractFactory())).status_code == 403


@pytest.mark.parametrize("name", ["submit", "approve", "reject", "cancel", "attach"])
def test_actions_reject_get(client_with_perms, name):
    assert client_with_perms(*HR, "approve_contract").get(url(name, ContractFactory())).status_code == 405


# --- print ---------------------------------------------------------------------------

def test_print_preview_is_marked_until_approved(client_with_perms, settings):
    settings.COMPANY_NAME, settings.COMPANY_CR_NUMBER = "AFAQ TEST EST", "4030179240"
    settings.COMPANY_REPRESENTATIVE, settings.COMPANY_REPRESENTATIVE_AR = "Owner Name", "اسم المالك"
    client, draft, final = client_with_perms("view_contract"), ContractFactory(), approved()
    page = client.get(url("print", draft)).content.decode()
    assert "PREVIEW COPY ONLY" in page and "مرشح تجريبي" in page and "فني تكييف" in page
    assert "AFAQ TEST EST" in page and "4030179240" in page and "Owner Name" in page and "اسم المالك" in page
    assert "الهند" in page and "India" in page                      # nationality in both languages
    assert "company_logo.png" in page and "1-1" in page
    page = client.get(url("print", final)).content.decode()
    assert "PREVIEW COPY ONLY" not in page
    assert services.hijri(final.issued_on) in page


def test_print_shows_extra_terms_safely(client_with_perms):
    contract = ContractFactory(extra_terms_en="<script>alert(1)</script>", extra_terms_ar="شرط إضافي")
    page = client_with_perms("view_contract").get(url("print", contract)).content.decode()
    assert "<script>alert(1)" not in page and "&lt;script&gt;" in page and "شرط إضافي" in page


# --- attachments -----------------------------------------------------------------------

def test_attachment_upload_and_private_download(client_with_perms):
    client, contract = client_with_perms(*HR), approved()
    client.post(url("attach", contract), {"file": SimpleUploadedFile("signed.pdf", b"%PDF-1.4 x")})
    attachment = contract.attachments.get()
    link = url("attachment", contract, attachment.pk)
    assert link in client.get(contract.get_absolute_url()).content.decode()
    response = client.get(link)
    assert b"".join(response.streaming_content) == b"%PDF-1.4 x"
    assert client.get(url("attachment", ContractFactory(), attachment.pk)).status_code == 404
    attachment.file.storage.delete(attachment.file.name)
    assert client.get(link).status_code == 404


def test_bad_attachments_are_refused(client_with_perms):
    client, contract = client_with_perms(*HR), ContractFactory()
    for files in ({"file": SimpleUploadedFile("run.exe", b"MZ")}, {}):
        response = client.post(url("attach", contract), files, follow=True)
        assert any(m.level_tag == "error" for m in response.context["messages"])
    assert not contract.attachments.exists()


def test_attachment_download_needs_permission(no_perm_client):
    contract = ContractFactory()
    attachment = contract.attachments.create(file=SimpleUploadedFile("a.pdf", b"x"), uploaded_by=contract.created_by)
    assert no_perm_client.get(url("attachment", contract, attachment.pk)).status_code == 403


# --- list and export ---------------------------------------------------------------------

def test_list_filters_and_sidebar(client_with_perms):
    today = timezone.localdate()
    ending = approved(name_en="Ending Soon", start_date=today - dt.timedelta(days=600), end_date=today + dt.timedelta(days=20))
    draft = ContractFactory(name_en="Draft Person")
    client = client_with_perms("view_contract", "view_employee")
    page = client.get(url("list")).content.decode()
    assert ending.number in page and draft.number in page and 'aria-current="page"' in page
    for query, yes, no in (("?status=draft", draft, ending), ("?status=ending", ending, draft), ("?q=soon", ending, draft)):
        page = client.get(url("list") + query).content.decode()
        assert yes.number in page and no.number not in page
    assert "No contracts found" in client.get(url("list") + "?q=nobody").content.decode()


def test_excel_list_respects_filters_and_is_formula_safe(client_with_perms):
    ContractFactory(name_en="=1+1")
    approved(name_en="Other")
    response = client_with_perms("view_contract").get(url("export") + "?status=draft")
    sheet = openpyxl.load_workbook(io.BytesIO(response.content)).active
    rows = list(sheet.iter_rows())
    assert len(rows) == 2 and rows[1][1].value == "=1+1" and rows[1][1].data_type == "s"
    assert rows[1][-2].value == 2800


def test_admin_pages_open(admin_client):
    contract = ContractFactory()
    assert admin_client.get(reverse("admin:contracts_contract_change", args=[contract.pk])).status_code == 200
    assert admin_client.get(reverse("admin:contracts_contractclause_changelist")).status_code == 200
    assert admin_client.get(reverse("admin:contracts_contract_add")).status_code == 403


def test_sidebar_link_needs_permission(viewer_client):
    assert reverse("contracts:list") not in viewer_client.get(reverse("hr:employee_list")).content.decode()


def test_edit_form_opens_with_the_saved_values(client_with_perms):
    contract = ContractFactory(name_en="Saved Name")
    page = client_with_perms(*HR).get(url("edit", contract)).content.decode()
    assert 'value="Saved Name"' in page and contract.start_date.isoformat() in page
```

### core/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### core/tests/test_dashboard.py

| Field | Value |
| --- | --- |
| Bytes | 3727 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: home dashboard (KPIs respect permissions)."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.urls import reverse
from django.utils import timezone

from hr.models import Employee
from hr.tests.factories import EmployeeFactory
from payroll.services import generate_payslips
from payroll.tests.factories import PayrollRunFactory, SalaryStructureFactory

pytestmark = pytest.mark.django_db

HOME = reverse("home")


def this_month_run():
    today = timezone.localdate()
    return PayrollRunFactory(year=today.year, month=today.month)


def test_anonymous_redirected_to_login(client):
    response = client.get(HOME)
    assert response.status_code == 302
    assert response.url.startswith(reverse("login"))


def test_login_lands_on_dashboard(settings):
    assert settings.LOGIN_REDIRECT_URL == "home"


def test_employee_kpis(viewer_client):
    today = timezone.localdate()
    EmployeeFactory.create_batch(3)
    EmployeeFactory(id_expiry=today + dt.timedelta(days=10))
    EmployeeFactory(status=Employee.Status.TERMINATED, termination_date=dt.date(2025, 1, 1))

    ctx = viewer_client.get(HOME).context

    assert ctx["active_employees"] == 4
    assert ctx["expiring_count"] == 1
    assert len(ctx["expiring"]) == 1


def test_expired_document_is_flagged_without_payroll_permission(viewer_client):
    EmployeeFactory(id_expiry=timezone.localdate() - dt.timedelta(days=3))
    html = viewer_client.get(HOME).content.decode()
    assert "badge-expired" in html


def test_expiring_list_is_capped_at_five(viewer_client):
    today = timezone.localdate()
    for i in range(7):
        EmployeeFactory(id_expiry=today + dt.timedelta(days=i))

    ctx = viewer_client.get(HOME).context

    assert ctx["expiring_count"] == 7
    assert len(ctx["expiring"]) == 5


def test_payroll_card_hidden_without_permission(viewer_client):
    this_month_run()
    response = viewer_client.get(HOME)
    assert response.context["show_payroll"] is False
    assert reverse("payroll:run_list") not in response.content.decode()


def test_payroll_card_shows_current_month_run(client_with_perms):
    client = client_with_perms("view_employee", "view_payrollrun")
    SalaryStructureFactory()
    run = this_month_run()
    generate_payslips(run)

    ctx = client.get(HOME).context

    assert ctx["show_payroll"] is True
    assert ctx["current_run"] == run
    assert ctx["current_totals"]["net"] == D("7200.00")


def test_payroll_card_when_month_not_created_yet(client_with_perms):
    client = client_with_perms("view_payrollrun")
    response = client.get(HOME)
    assert response.context["current_run"] is None
    assert "not been created" in response.content.decode()


def test_user_without_any_permission_sees_no_numbers(no_perm_client):
    EmployeeFactory()
    response = no_perm_client.get(HOME)

    assert response.status_code == 200
    assert response.context["show_employees"] is False
    assert "active_employees" not in response.context


def test_quick_actions_follow_permissions(client_with_perms):
    client = client_with_perms("view_employee", "add_employee")
    html = client.get(HOME).content.decode()
    assert reverse("hr:employee_create") in html
    assert reverse("payroll:run_list") not in html


def test_payroll_card_ignores_other_months(client_with_perms):
    client = client_with_perms("view_payrollrun")
    today = timezone.localdate()
    PayrollRunFactory(year=today.year - 1, month=today.month)

    assert client.get(HOME).context["current_run"] is None


def test_no_add_employee_action_without_permission(viewer_client):
    html = viewer_client.get(HOME).content.decode()
    assert reverse("hr:employee_create") not in html
```

### core/tests/test_deployment.py

| Field | Value |
| --- | --- |
| Bytes | 3626 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Guard rails for the production setup (Docker + Nginx + Gunicorn).

Docker itself is not run here; these tests pin the settings that would
silently break production: Django's deploy checks, upload limits, uploaded
files never being public, matching PostgreSQL versions for backups."""

import os
import re
import subprocess
import sys
from pathlib import Path

from django.conf import settings

from expenses.validators import MAX_RECEIPT_BYTES

ROOT = Path(settings.BASE_DIR)


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def test_django_deploy_checks_pass_with_production_settings():
    env = dict(
        os.environ,
        DEBUG="False",
        HTTPS="True",
        SECRET_KEY="[REDACTED:SECRET]",
        ALLOWED_HOSTS="erp.example.com",
        ADMIN_URL="manage-7f3k/",
        EMAIL_HOST="smtp.example.com",     # production must send real mail (password resets)
    )
    result = subprocess.run(
        [sys.executable, "manage.py", "check", "--deploy", "--fail-level", "WARNING"],
        cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    assert result.returncode == 0, result.stdout + result.stderr


# --- nginx ------------------------------------------------------------------------

def nginx():
    """Active nginx configuration: commented-out lines (the HTTPS template) do not count."""
    lines = read("deploy/nginx.conf").splitlines()
    return "\n".join(line for line in lines if not line.lstrip().startswith("#"))


def test_nginx_allows_the_largest_upload():
    match = re.search(r"client_max_body_size\s+(\d+)m;", nginx())
    assert match and int(match[1]) * 1024 * 1024 > MAX_RECEIPT_BYTES


def test_nginx_passes_what_django_needs():
    conf = nginx()
    for header in ("proxy_set_header Host $host;", "proxy_set_header X-Forwarded-Proto $scheme;",
                   "proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;"):
        assert header in conf
    assert "proxy_pass http://web:8000;" in conf


def test_nginx_serves_static_but_never_uploaded_files():
    conf = nginx()
    assert "location /static/" in conf
    assert "/media" not in conf          # receipts / IDs only through permission-checked views


# --- docker -----------------------------------------------------------------------

def test_backup_client_matches_database_server_version():
    """pg_dump must be at least the server's major version or backups fail."""
    server = re.search(r"image:\s*postgres:(\d+)", read("docker-compose.yml"))
    client = re.search(r"postgresql-client-(\d+)", read("Dockerfile"))
    assert server and client and client[1] == server[1]


def test_web_runs_gunicorn_and_keeps_data_in_volumes():
    compose = read("docker-compose.yml")
    assert "gunicorn config.wsgi:application" in compose
    for volume in ("media:/app/media", "backups:/app/backups_data", "pgdata:/var/lib/postgresql"):
        assert volume in compose
    assert "DB_HOST: db" in compose


def test_secrets_and_local_data_stay_out_of_the_image():
    ignored = read(".dockerignore").split()
    for entry in (".env", "venv", "media", "backups_data", ".git"):
        assert entry in ignored


def test_gunicorn_is_a_pinned_requirement():
    assert re.search(r"^gunicorn==\d", read("requirements.txt"), re.MULTILINE)


def test_entrypoint_migrates_and_collects_static():
    script = read("deploy/entrypoint.sh")
    assert "manage.py migrate --noinput" in script
    assert "manage.py collectstatic --noinput" in script
    assert script.startswith("#!/bin/sh") and "set -e" in script
```

### core/tests/test_health_integration.py

| Field | Value |
| --- | --- |
| Bytes | 1094 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: URL -> view -> real PostgreSQL test database."""

from unittest import mock

import pytest
from django.db import OperationalError, connection
from django.urls import reverse


@pytest.mark.django_db
def test_tests_run_against_real_postgresql():
    assert connection.vendor == "postgresql"


@pytest.mark.django_db
def test_health_endpoint_reports_ok_with_real_db(client):
    response = client.get(reverse("core:health"))

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


@pytest.mark.django_db
def test_health_endpoint_returns_503_when_db_is_down(client):
    with mock.patch(
        "core.health.connection.cursor",
        side_effect=OperationalError("connection refused"),
    ):
        response = client.get(reverse("core:health"))

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "error"}


@pytest.mark.django_db
def test_health_endpoint_rejects_post(client):
    response = client.post(reverse("core:health"))

    assert response.status_code == 405
```

### core/tests/test_health_unit.py

| Field | Value |
| --- | --- |
| Bytes | 1056 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: database health check logic, isolated from a real DB."""

from unittest import mock

from django.db import OperationalError

from core.health import check_database


def test_check_database_returns_true_when_query_succeeds():
    fake_cursor = mock.MagicMock()
    fake_cursor.__enter__.return_value.fetchone.return_value = (1,)

    with mock.patch("core.health.connection") as fake_conn:
        fake_conn.cursor.return_value = fake_cursor
        assert check_database() is True


def test_check_database_returns_false_when_db_is_down():
    with mock.patch("core.health.connection") as fake_conn:
        fake_conn.cursor.side_effect = OperationalError("connection refused")
        assert check_database() is False


def test_check_database_returns_false_on_unexpected_result():
    fake_cursor = mock.MagicMock()
    fake_cursor.__enter__.return_value.fetchone.return_value = None

    with mock.patch("core.health.connection") as fake_conn:
        fake_conn.cursor.return_value = fake_cursor
        assert check_database() is False
```

### core/tests/test_i18n.py

| Field | Value |
| --- | --- |
| Bytes | 5431 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Arabic translations: complete, placeholder-safe, compiled, and actually used.

The catalogue is built with tools/i18n.py (Babel; no GNU gettext needed).
"""

import re
from pathlib import Path

import pytest
from babel.messages.pofile import read_po
from django.conf import settings
from django.urls import reverse
from django.utils import translation

from tools import i18n

PO = Path(settings.BASE_DIR) / "locale" / "ar" / "LC_MESSAGES" / "django.po"
MO = PO.with_suffix(".mo")
PLACEHOLDER = re.compile(r"%\((\w+)\)[sd]|%[sd]|\{\{\s*\w+\s*\}\}")


@pytest.fixture(scope="module")
def catalog():
    with PO.open("rb") as fh:
        return read_po(fh, locale="ar")


def messages(catalog):
    return [m for m in catalog if m.id]


# --- extraction ------------------------------------------------------------------

def test_extraction_finds_strings_from_python_and_templates():
    ids = {m.id if isinstance(m.id, str) else m.id[0] for m in i18n.extract() if m.id}
    assert "Employees" in ids                                  # templates
    assert "Expiring documents" in ids
    assert "Saudi nationals must have a National ID starting with 1." in ids   # python
    assert "%(n)s completed job" in ids                       # blocktranslate count (singular)


def test_catalogue_is_up_to_date_with_the_code(catalog):
    extracted = {m.id if isinstance(m.id, str) else m.id[0] for m in i18n.extract() if m.id}
    in_po = {m.id if isinstance(m.id, str) else m.id[0] for m in messages(catalog)}
    missing = sorted(extracted - in_po)
    assert not missing, f"run `python tools/i18n.py update`; new strings: {missing[:10]}"


# --- completeness & safety -------------------------------------------------------

def test_every_string_is_translated(catalog):
    untranslated = [m.id for m in messages(catalog) if not i18n.is_translated(m)]
    assert not untranslated, untranslated[:15]


def test_no_fuzzy_translations(catalog):
    assert not [m.id for m in messages(catalog) if m.fuzzy]


def test_arabic_has_six_plural_forms(catalog):
    assert catalog.num_plurals == 6
    assert "n%100>=11 && n%100<=99 ? 4" in catalog.plural_expr    # Django's rule, not Babel's
    for m in messages(catalog):
        if m.pluralizable:
            assert len(m.string) == 6 and all(m.string), m.id


def test_placeholders_are_preserved(catalog):
    problems = []
    for m in messages(catalog):
        ids = m.id if isinstance(m.id, (list, tuple)) else (m.id,)
        strings = m.string if isinstance(m.string, (list, tuple)) else (m.string,)
        expected = {p for s in ids for p in PLACEHOLDER.findall(s)}
        for s in strings:
            if set(PLACEHOLDER.findall(s)) - expected:
                problems.append(m.id)  # pragma: no cover - only on failure
        # every named placeholder of the singular must survive in the main translation
        named = set(re.findall(r"%\((\w+)\)", ids[-1]))
        if strings and named - set(re.findall(r"%\((\w+)\)", strings[-1])):
            problems.append(m.id)  # pragma: no cover - only on failure
    assert not problems, problems[:10]


def test_translations_contain_arabic_script(catalog):
    latin_only = [
        m.id for m in messages(catalog)
        if isinstance(m.string, str) and m.string and not re.search(r"[؀-ۿ]", m.string)
        and m.string not in i18n.KEEP_AS_IS
    ]
    assert not latin_only, latin_only[:15]


def test_compiled_catalogue_matches_po():
    assert MO.exists(), "run `python tools/i18n.py compile`"
    assert i18n.compile_bytes(PO) == MO.read_bytes(), "run `python tools/i18n.py compile`"


# --- the running app ------------------------------------------------------------------

def test_gettext_returns_arabic():
    with translation.override("ar"):
        assert translation.gettext("Employees") == "الموظفون"


@pytest.mark.django_db
def test_dashboard_and_sidebar_render_in_arabic(admin_client):
    html = admin_client.get(reverse("home"), HTTP_ACCEPT_LANGUAGE="ar").content.decode()
    assert 'dir="rtl"' in html
    assert "لوحة التحكم" in html          # Dashboard
    assert "الموظفون" in html             # Employees
    assert ">Dashboard<" not in html


@pytest.mark.django_db
def test_model_choices_and_validation_messages_in_arabic():
    from hr.models import Employee

    with translation.override("ar"):
        assert str(Employee.Status.ACTIVE.label) == "نشط"
        assert "1" in translation.gettext("Saudi nationals must have a National ID starting with 1.")


@pytest.mark.django_db
def test_switching_language_back_to_english(admin_client):
    html = admin_client.get(reverse("home"), HTTP_ACCEPT_LANGUAGE="en").content.decode()
    assert "Dashboard" in html and 'dir="ltr"' in html


def test_po_matches_the_translation_source(catalog):
    """tools/ar_translations.py is the source; the .po must not drift from it."""
    from tools.ar_translations import AR

    by_id = {(tuple(m.id) if isinstance(m.id, (list, tuple)) else m.id): m for m in messages(catalog)}
    drift = []
    for key, value in AR.items():
        expected = tuple(value) if isinstance(value, list) else value
        actual = by_id[key].string
        if (tuple(actual) if isinstance(actual, (list, tuple)) else actual) != expected:
            drift.append(key)  # pragma: no cover - only on failure
    assert not drift, f"run `python tools/i18n.py translate`; changed: {drift[:5]}"
```

### core/tests/test_layout.py

| Field | Value |
| --- | --- |
| Bytes | 3992 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: app shell (sidebar, active item, fonts, auth layout)."""

import re

import pytest
from django.urls import reverse

pytestmark = pytest.mark.django_db


def sidebar(html: str) -> str:
    match = re.search(r'<nav class="sidebar-nav".*?</nav>', html, re.S)
    assert match, "sidebar missing"
    return match.group(0)


def test_sidebar_links_follow_permissions(viewer_client):
    nav = sidebar(viewer_client.get(reverse("home")).content.decode())

    assert reverse("home") in nav
    assert reverse("hr:employee_list") in nav
    assert reverse("hr:expiring_documents") in nav
    assert reverse("payroll:run_list") not in nav
    assert reverse("admin:index") not in nav


def test_sidebar_shows_payroll_and_admin_when_allowed(admin_client):
    nav = sidebar(admin_client.get(reverse("home")).content.decode())
    assert reverse("payroll:run_list") in nav
    assert reverse("admin:index") in nav


@pytest.mark.parametrize(
    "url_name, active_href",
    [
        ("home", "home"),
        ("hr:employee_list", "hr:employee_list"),
        ("hr:employee_create", "hr:employee_list"),
        ("hr:expiring_documents", "hr:expiring_documents"),
        ("payroll:run_list", "payroll:run_list"),
    ],
)
def test_current_section_is_marked_active(admin_client, url_name, active_href):
    nav = sidebar(admin_client.get(reverse(url_name)).content.decode())
    active = re.findall(r'<a [^>]*aria-current="page"[^>]*>', nav)

    assert len(active) == 1
    assert f'href="{reverse(active_href)}"' in active[0]


def test_fonts_are_served_locally(viewer_client):
    html = viewer_client.get(reverse("home")).content.decode()
    assert "fonts.googleapis.com" not in html
    assert "css/app.css" in html


def test_login_page_uses_auth_layout_without_sidebar(client):
    html = client.get(reverse("login")).content.decode()
    assert 'class="sidebar-nav"' not in html
    assert 'class="auth-card"' in html


def test_header_shows_user_initials(client, django_user_model):
    user = django_user_model.objects.create_user(
        "ahmed", password="[REDACTED:SECRET]", first_name="Ahmed", last_name="Khan"
    )
    client.force_login(user)
    html = client.get(reverse("home")).content.decode()
    assert ">AK<" in html


def test_navigation_without_resolved_url_marks_nothing_active(rf):
    from core.context_processors import navigation

    request = rf.get("/no-such-page/")   # RequestFactory: no resolver_match
    assert navigation(request) == {"nav_section": ""}


def test_404_page_does_not_crash_the_layout(viewer_client):
    assert viewer_client.get("/no-such-page/").status_code == 404


def test_salary_page_highlights_employees_section(admin_client):
    from hr.tests.factories import EmployeeFactory

    emp = EmployeeFactory()
    nav = sidebar(admin_client.get(reverse("payroll:employee_salary", args=[emp.pk])).content.decode())
    active = re.findall(r'<a [^>]*aria-current="page"[^>]*>', nav)
    assert len(active) == 1
    assert f'href="{reverse("hr:employee_list")}"' in active[0]


def test_sidebar_hides_employees_without_permission(no_perm_client):
    nav = sidebar(no_perm_client.get(reverse("home")).content.decode())
    assert reverse("hr:employee_list") not in nav
    assert reverse("hr:expiring_documents") not in nav


def test_every_font_referenced_in_css_exists():
    from pathlib import Path

    from django.contrib.staticfiles import finders

    css_path = Path(finders.find("css/app.css"))
    urls = re.findall(r'url\("([^"]+)"\)', css_path.read_text(encoding="utf-8"))
    assert urls, "no fonts referenced"
    for url in urls:
        assert (css_path.parent / url).resolve().is_file(), url


@pytest.mark.parametrize("url_name", ["home", "login"])
def test_stylesheet_url_is_cache_busted(admin_client, client, url_name):
    c = client if url_name == "login" else admin_client
    html = c.get(reverse(url_name)).content.decode()
    assert re.search(r'href="/static/css/app\.css\?v=[0-9a-f]{10}"', html)
```

### core/tests/test_money.py

| Field | Value |
| --- | --- |
| Bytes | 433 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: shared money helper."""

from decimal import Decimal as D

from core.money import money


def test_money_rounds_half_up_to_two_places():
    assert money("10.005") == D("10.01")
    assert money("10.004") == D("10.00")
    assert money(3) == D("3.00")
    assert money(D("-1.005")) == D("-1.01")


def test_payroll_uses_the_shared_helper():
    from payroll import calculations

    assert calculations.money is money
```

### core/tests/test_serve.py

| Field | Value |
| --- | --- |
| Bytes | 4903 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""`manage.py serve`: the production web server (Waitress) for a Windows server
without Docker, plus WhiteNoise serving the collected static files."""

import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from django.conf import settings
from django.core.management import CommandError, call_command
from django.test import RequestFactory, override_settings

from config.wsgi import application

ROOT = Path(settings.BASE_DIR)


@pytest.fixture
def waitress_calls(monkeypatch):
    calls = []
    monkeypatch.setattr("core.management.commands.serve.serve",
                        lambda app, **kwargs: calls.append((app, kwargs)))
    return calls


# --- unit -------------------------------------------------------------------------

@override_settings(DEBUG=False, SERVE_HOST="0.0.0.0", SERVE_PORT=8000, SERVE_THREADS=8)
def test_serve_runs_the_django_application_with_the_configured_address(waitress_calls):
    call_command("serve")
    [(app, kwargs)] = waitress_calls
    assert app is application
    assert kwargs["host"] == "0.0.0.0"
    assert kwargs["port"] == 8000
    assert kwargs["threads"] == 8


@override_settings(DEBUG=False)
def test_command_line_options_override_the_settings(waitress_calls):
    call_command("serve", host="127.0.0.1", port=8123, threads=2)
    [(_, kwargs)] = waitress_calls
    assert (kwargs["host"], kwargs["port"], kwargs["threads"]) == ("127.0.0.1", 8123, 2)


@override_settings(DEBUG=False, HTTPS=False)
def test_server_header_does_not_advertise_the_software(waitress_calls):
    call_command("serve")
    [(_, kwargs)] = waitress_calls
    assert kwargs["ident"] == "AfaqERP"


@override_settings(DEBUG=True)
def test_refuses_to_serve_with_debug_on(waitress_calls):
    """DEBUG pages show settings and code to anyone on the network."""
    with pytest.raises(CommandError, match="DEBUG"):
        call_command("serve")
    assert waitress_calls == []


def test_serve_defaults_are_safe():
    assert 4 <= settings.SERVE_THREADS <= 32


def test_whitenoise_runs_right_after_the_security_middleware():
    middleware = settings.MIDDLEWARE
    assert middleware[0] == "django.middleware.security.SecurityMiddleware"
    assert middleware[1] == "whitenoise.middleware.WhiteNoiseMiddleware"


# --- integration ------------------------------------------------------------------

def test_whitenoise_serves_collected_static_files(tmp_path):
    from whitenoise.middleware import WhiteNoiseMiddleware

    with override_settings(STATIC_ROOT=tmp_path):
        call_command("collectstatic", interactive=False, verbosity=0)
        middleware = WhiteNoiseMiddleware(lambda request: pytest.fail("reached Django"))
        response = middleware(RequestFactory().get("/static/css/app.css"))
    assert response.status_code == 200
    body = b"".join(response.streaming_content)
    assert body == (ROOT / "static" / "css" / "app.css").read_bytes()


def test_whitenoise_never_serves_uploaded_files(tmp_path):
    from whitenoise.middleware import WhiteNoiseMiddleware

    passed_on = []
    with override_settings(STATIC_ROOT=tmp_path):
        middleware = WhiteNoiseMiddleware(lambda request: passed_on.append(request.path) or "django")
        assert middleware(RequestFactory().get("/media/receipts/x.pdf")) == "django"
    assert passed_on == ["/media/receipts/x.pdf"]


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def test_serve_answers_real_http_requests():
    """Start the real server in a separate process and load the login page.
    The port comes from SERVE_PORT (as in .env on the server), not from --port."""
    port = free_port()
    env = dict(os.environ, DEBUG="False", ALLOWED_HOSTS="127.0.0.1", HTTPS="False",
               SERVE_PORT=str(port))
    server = subprocess.Popen(
        [sys.executable, "manage.py", "serve", "--host", "127.0.0.1"],
        cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    try:
        deadline = time.monotonic() + 30
        while True:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/accounts/login/", timeout=5) as resp:
                    status, server_header, page = resp.status, resp.headers["Server"], resp.read()
                break
            except OSError:
                if server.poll() is not None or time.monotonic() > deadline:
                    raise AssertionError(server.stdout.read().decode(errors="replace")) from None
                time.sleep(0.3)
    finally:
        server.terminate()
        server.wait(timeout=10)
    assert status == 200
    assert server_header == "AfaqERP"
    assert b'name="password"' in page
```

### core/tests/test_settings.py

| Field | Value |
| --- | --- |
| Bytes | 927 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: project-wide settings the ERP depends on."""

from django.conf import settings


def test_database_engine_is_postgresql():
    assert settings.DATABASES["default"]["ENGINE"] == "django.db.backends.postgresql"


def test_secret_key_is_not_the_generated_insecure_default():
    assert not settings.SECRET_KEY.startswith("django-insecure-")


def test_timezone_is_riyadh_and_tz_aware():
    assert settings.TIME_ZONE == "Asia/Riyadh"
    assert settings.USE_TZ is True


def test_arabic_and_english_are_enabled():
    codes = [code for code, _ in settings.LANGUAGES]
    assert codes == ["en", "ar"]


def test_core_app_is_installed():
    assert "core" in settings.INSTALLED_APPS


def test_hr_and_audit_history_are_installed():
    assert "hr" in settings.INSTALLED_APPS
    assert "simple_history" in settings.INSTALLED_APPS
    assert "simple_history.middleware.HistoryRequestMiddleware" in settings.MIDDLEWARE
```

### core/tests/test_ui_tags.py

| Field | Value |
| --- | --- |
| Bytes | 2816 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: UI template helpers."""

import datetime as dt

import pytest
from django.template import Context, Template
from django.utils import timezone

from core.templatetags.ui import days_left, expiry_tone, initials


@pytest.mark.parametrize(
    "name, expected",
    [
        ("Ahmed Khan", "AK"),
        ("sara", "S"),
        ("Mohammed bin Salman Al Saud", "MS"),   # first + last word
        ("  ahmed   khan  ", "AK"),
        ("أحمد خان", "أخ"),
        ("", "?"),
        (None, "?"),
    ],
)
def test_initials(name, expected):
    assert initials(name) == expected


def test_icon_tag_renders_inline_svg():
    html = Template('{% load ui %}{% icon "users" %}').render(Context())
    assert html.startswith("<svg")
    assert 'aria-hidden="true"' in html


def test_icon_tag_unknown_name_fails_loudly():
    with pytest.raises(Exception):
        Template('{% load ui %}{% icon "does-not-exist" %}').render(Context())


# --- expiry helpers -------------------------------------------------------------

def _in(days):
    return timezone.localdate() + dt.timedelta(days=days)


def test_days_left():
    assert days_left(_in(10)) == 10
    assert days_left(_in(0)) == 0
    assert days_left(_in(-3)) == -3
    assert days_left(None) is None


@pytest.mark.parametrize(
    "days, tone",
    [(-1, "expired"), (0, "soon"), (30, "soon"), (31, "ok")],
)
def test_expiry_tone(days, tone):
    assert expiry_tone(_in(days)) == tone


def test_expiry_tone_for_missing_date():
    assert expiry_tone(None) == "none"


def test_absolute():
    from core.templatetags.ui import absolute

    assert absolute(-3) == 3
    assert absolute(4) == 4


# --- cache-busted static assets ---------------------------------------------------

def test_asset_url_has_content_version(tmp_path, monkeypatch):
    from core.templatetags import ui

    f = tmp_path / "app.css"
    f.write_bytes(b"body{color:red}")
    monkeypatch.setattr(ui.finders, "find", lambda path: str(f))

    url = ui.asset("css/app.css")

    assert url.startswith("/static/css/app.css?v=")
    assert len(url.split("?v=")[1]) == 10


def test_asset_version_changes_when_file_changes(tmp_path, monkeypatch):
    import os

    from core.templatetags import ui

    f = tmp_path / "app.css"
    f.write_bytes(b"body{color:red}")
    monkeypatch.setattr(ui.finders, "find", lambda path: str(f))
    first = ui.asset("css/app.css")

    f.write_bytes(b"body{color:blue}")
    os.utime(f, (f.stat().st_atime, f.stat().st_mtime + 5))   # new mtime

    assert ui.asset("css/app.css") != first


def test_asset_for_missing_file_falls_back_to_plain_url(monkeypatch):
    from core.templatetags import ui

    monkeypatch.setattr(ui.finders, "find", lambda path: None)
    assert ui.asset("css/missing.css") == "/static/css/missing.css"
```

### core/tests/test_validators.py

| Field | Value |
| --- | --- |
| Bytes | 909 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: shared Saudi validators."""

import pytest
from django.core.exceptions import ValidationError

from core.validators import validate_postal_code, validate_saudi_vat_number


def test_vat_number_shared_with_expenses():
    from expenses import validators as expense_validators

    assert expense_validators.validate_saudi_vat_number is validate_saudi_vat_number


def test_valid_vat_number():
    validate_saudi_vat_number("300000000000003")


@pytest.mark.parametrize("bad", ["200000000000003", "300000000000002", "30000000000003", ""])
def test_invalid_vat_number(bad):
    with pytest.raises(ValidationError):
        validate_saudi_vat_number(bad)


def test_valid_postal_code():
    validate_postal_code("12345")


@pytest.mark.parametrize("bad", ["1234", "123456", "1234a", ""])
def test_invalid_postal_code(bad):
    with pytest.raises(ValidationError):
        validate_postal_code(bad)
```

### core/tests/test_windows_deploy.py

| Field | Value |
| --- | --- |
| Bytes | 6121 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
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
    assert "SECRET_KEY='[REDACTED:SECRET]'" in text      # the value it replaces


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
```

### customers/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### customers/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 610 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import factory

from customers.models import Customer


class CustomerFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Customer

    name = factory.Sequence(lambda n: f"Customer {n}")
    kind = Customer.Kind.INDIVIDUAL
    mobile = factory.Sequence(lambda n: f"055{n:07d}")
    city = "Riyadh"


class BusinessCustomerFactory(CustomerFactory):
    kind = Customer.Kind.BUSINESS
    name = factory.Sequence(lambda n: f"Company {n} LLC")
    vat_number = "300000000000003"
    district = "Al Olaya"
    street = "King Fahd Road"
    building_number = "1234"
    postal_code = "12211"
```

### customers/tests/mutations.py

| Field | Value |
| --- | --- |
| Bytes | 2043 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Deliberate bugs for tools/break_check.py: (title, file, original, broken)."""

M = "customers/models.py"
V = "customers/views.py"
CV = "core/validators.py"

MUTATIONS = [
    ("Postal code of any length", CV,
     r'_POSTAL_CODE_RE = re.compile(r"^\d{5}$")', r'_POSTAL_CODE_RE = re.compile(r"^\d+$")'),
    ("Building number may contain letters", CV,
     r'_BUILDING_NUMBER_RE = re.compile(r"^\d{4}$")', r'_BUILDING_NUMBER_RE = re.compile(r"^\w{4}$")'),
    ("Mobile not validated", M,
     'max_length=10, validators=[validate_saudi_mobile])', "max_length=10)"),
    ("Individual may have a VAT number", M,
     "        if self.vat_number and self.kind == self.Kind.INDIVIDUAL:", "        if False:"),
    ("VAT business without address allowed", M,
     "        if self.vat_number and self.kind == self.Kind.BUSINESS:", "        if False:"),
    ("Postal code not required for B2B", M,
     'B2B_ADDRESS_FIELDS = ("street", "building_number", "city", "postal_code")',
     'B2B_ADDRESS_FIELDS = ("street", "building_number", "city")'),
    ("Duplicate VAT numbers allowed", M,
     '                fields=["vat_number"],\n                condition=~Q(vat_number=""),',
     '                fields=["vat_number", "name"],\n                condition=~Q(vat_number=""),'),
    ("Address line drops postal code", M,
     "city = \" \".join(p for p in (self.city, self.postal_code) if p)",
     "city = self.city"),
    ("Search ignores mobile", M,
     "                | Q(mobile__icontains=term)\n", ""),
    ("Inactive customers listed by default", V,
     "qs = Customer.objects.all() if show_all else Customer.objects.active()",
     "qs = Customer.objects.all()"),
    ("Create needs only view permission", V,
     '@permission_required("customers.add_customer", raise_exception=True)',
     '@permission_required("customers.view_customer", raise_exception=True)'),
    ("Customer page hides jobs", V,
     'jobs = customer.jobs.order_by("-created_at")[:50] if request.user.has_perm("jobs.view_job") else []',
     "jobs = []"),
]
```

### customers/tests/test_models.py

| Field | Value |
| --- | --- |
| Bytes | 2534 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: Customer rules."""

import pytest
from django.core.exceptions import ValidationError

from customers.models import Customer
from customers.tests.factories import BusinessCustomerFactory, CustomerFactory

pytestmark = pytest.mark.django_db


def errors(customer):
    with pytest.raises(ValidationError) as exc:
        customer.full_clean()
    return exc.value.message_dict


def test_individual_needs_only_name_and_mobile():
    CustomerFactory(email="", vat_number="", street="").full_clean()


def test_vat_registered_business_needs_full_address():
    c = BusinessCustomerFactory(street="", building_number="", postal_code="")
    assert {"street", "building_number", "postal_code"} <= set(errors(c))


def test_complete_business_customer_is_valid():
    BusinessCustomerFactory().full_clean()


def test_business_without_vat_number_does_not_need_address():
    BusinessCustomerFactory(vat_number="", street="", building_number="", postal_code="").full_clean()


def test_individual_cannot_have_vat_number():
    c = CustomerFactory(vat_number="300000000000003")
    assert "vat_number" in errors(c)


@pytest.mark.parametrize(
    "field, bad",
    [("mobile", "12345"), ("vat_number", "123"), ("postal_code", "12"), ("building_number", "12a4")],
)
def test_field_formats(field, bad):
    c = BusinessCustomerFactory()
    setattr(c, field, bad)
    assert field in errors(c)


def test_vat_number_is_unique_when_present():
    BusinessCustomerFactory(vat_number="300000000000003")
    c = BusinessCustomerFactory.build(vat_number="300000000000003")
    assert "vat_number" in errors(c)


def test_many_customers_without_vat_number_allowed():
    CustomerFactory(vat_number="")
    CustomerFactory(vat_number="").full_clean()


def test_address_line():
    c = BusinessCustomerFactory.build(
        building_number="1234", street="King Fahd Rd", district="Olaya", city="Riyadh", postal_code="12211"
    )
    assert c.address_line == "1234 King Fahd Rd, Olaya, Riyadh 12211"
    assert CustomerFactory.build(street="", district="", city="", building_number="", postal_code="").address_line == ""


def test_search_and_str():
    a = CustomerFactory(name="Ahmed Trading", mobile="0551112222")
    CustomerFactory(name="Other")
    assert list(Customer.objects.search("ahmed")) == [a]
    assert list(Customer.objects.search("0551112222")) == [a]
    assert str(a) == "Ahmed Trading"


def test_changes_are_audited():
    c = CustomerFactory()
    c.name = "Renamed"
    c.save()
    assert c.history.count() == 2
```

### customers/tests/test_views.py

| Field | Value |
| --- | --- |
| Bytes | 2959 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: customer pages."""

import pytest
from django.urls import reverse

from customers.models import Customer
from customers.tests.factories import CustomerFactory

pytestmark = pytest.mark.django_db

LIST_URL = reverse("customers:list")
CREATE_URL = reverse("customers:create")


@pytest.fixture
def sales(client_with_perms):
    return client_with_perms("view_customer", "add_customer", "change_customer", "view_job")


def form_data(**overrides):
    data = {
        "name": "Riyadh Towers Co.",
        "name_ar": "شركة أبراج الرياض",
        "kind": "business",
        "mobile": "0551234567",
        "email": "ops@example.com",
        "vat_number": "300000000000003",
        "city": "Riyadh",
        "district": "Al Olaya",
        "street": "King Fahd Road",
        "building_number": "1234",
        "postal_code": "12211",
        "is_active": "on",
    }
    data.update(overrides)
    return data


def test_requires_permission(viewer_client):
    assert viewer_client.get(LIST_URL).status_code == 403


def test_create_business_customer(sales):
    response = sales.post(CREATE_URL, form_data())
    c = Customer.objects.get()
    assert response.status_code == 302
    assert response.url == reverse("customers:detail", args=[c.pk])


def test_create_shows_address_errors(sales):
    response = sales.post(CREATE_URL, form_data(street="", postal_code=""))
    assert {"street", "postal_code"} <= set(response.context["form"].errors)
    assert not Customer.objects.exists()


def test_list_search(sales):
    CustomerFactory(name="Ahmed Trading")
    CustomerFactory(name="Zeta")
    names = [c.name for c in sales.get(LIST_URL, {"q": "ahmed"}).context["customers"]]
    assert names == ["Ahmed Trading"]


def test_list_hides_inactive_unless_asked(sales):
    CustomerFactory(name="Old Client", is_active=False)
    CustomerFactory(name="Live Client")
    assert [c.name for c in sales.get(LIST_URL).context["customers"]] == ["Live Client"]
    assert len(sales.get(LIST_URL, {"all": "1"}).context["customers"]) == 2


def test_update(sales):
    c = CustomerFactory()
    data = form_data(kind="individual", vat_number="", name="New Name")
    response = sales.post(reverse("customers:update", args=[c.pk]), data)
    c.refresh_from_db()
    assert response.status_code == 302
    assert c.name == "New Name"


def test_update_form_renders(sales):
    c = CustomerFactory()
    assert sales.get(reverse("customers:update", args=[c.pk])).status_code == 200


def test_detail_lists_customer_jobs(sales):
    from jobs.tests.factories import JobFactory

    job = JobFactory(title="AC not cooling")
    html = sales.get(reverse("customers:detail", args=[job.customer.pk])).content.decode()
    assert "AC not cooling" in html
    assert job.number in html


def test_viewer_cannot_create(client_with_perms):
    client = client_with_perms("view_customer")
    assert client.get(CREATE_URL).status_code == 403
```

### dataimport/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### dataimport/tests/helpers.py

| Field | Value |
| --- | --- |
| Bytes | 1655 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import csv
import io

from django.core.files.uploadedfile import SimpleUploadedFile
from openpyxl import Workbook


def xlsx_file(rows, name="data.xlsx"):
    """rows: list of lists, first row = headers."""
    wb = Workbook()
    ws = wb.active
    for row in rows:
        ws.append(row)
    buffer = io.BytesIO()
    wb.save(buffer)
    return SimpleUploadedFile(name, buffer.getvalue(),
                              content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")


def csv_file(rows, name="data.csv"):
    buffer = io.StringIO()
    csv.writer(buffer).writerows(rows)
    return SimpleUploadedFile(name, buffer.getvalue().encode("utf-8-sig"), content_type="text/csv")


EMPLOYEE_HEADERS = [
    "first_name", "last_name", "name_ar", "nationality", "id_number", "id_expiry", "passport_no",
    "passport_expiry", "date_of_birth", "gender", "department", "job_title", "hire_date", "mobile",
    "email", "bank_name", "iban",
]


def employee_row(**overrides):
    from hr.validators import build_saudi_iban

    row = {
        "first_name": "Ahmed", "last_name": "Khan", "name_ar": "أحمد خان", "nationality": "IN",
        "id_number": "2123456789", "id_expiry": "2027-05-01", "passport_no": "P1234567",
        "passport_expiry": "2028-05-01", "date_of_birth": "1990-03-15", "gender": "M",
        "department": "OPS", "job_title": "AC Technician", "hire_date": "2022-02-01",
        "mobile": "0512345678", "email": "ahmed@example.com", "bank_name": "Al Rajhi Bank",
        "iban": build_saudi_iban("80", "000000000000000001"),
    }
    row.update(overrides)
    return [row[h] for h in EMPLOYEE_HEADERS]
```

### dataimport/tests/mutations.py

| Field | Value |
| --- | --- |
| Bytes | 7097 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Deliberate bugs for tools/break_check.py: (title, file, original, broken)."""

R = "dataimport/reading.py"
I = "dataimport/importers.py"
V = "dataimport/views.py"
F = "dataimport/forms.py"
B = "templates/base.html"
T = "dataimport/templates/dataimport/upload.html"

MUTATIONS = [
    # --- reading ---
    ("Headers not normalised", R,
     'return re.sub(r"\\s+", "_", str(value or "").strip().lower())', 'return str(value or "")'),
    ("Blank rows kept", R, "        if all(_is_blank(v) for v in values):\n            continue",
     "        if False:\n            continue"),
    ("Whitespace-only cell not blank", R,
     "    return value is None or (isinstance(value, str) and not value.strip())", "    return value is None"),
    ("Any extension accepted", R, "    if not name.endswith(EXTENSIONS):", "    if False:"),
    ("Corrupt xlsx crashes", R, "    except Exception as exc:     # openpyxl", "    except ZeroDivisionError as exc:     # openpyxl"),
    ("No row limit", R, "        if len(result) == MAX_ROWS:", "        if False:"),
    ("Row limit off by one", R, "        if len(result) == MAX_ROWS:", "        if len(result) == MAX_ROWS - 1:"),
    ("Headerless file accepted", R, "    if not header or all(_is_blank(h) for h in header):", "    if not header:"),
    ("CSV BOM kept", R, '        text = raw.decode("utf-8-sig")', '        text = raw.decode("utf-8")'),
    ("Arabic Windows CSV crashes", R, "    except UnicodeDecodeError:\n        text", "    except LookupError:\n        text"),
    ("Float IDs keep .0", R, "    if isinstance(value, float) and value.is_integer():", "    if False:"),
    ("Text not trimmed", R, "    text = str(value).strip()", "    text = str(value)"),
    ("Mobile leading zero not restored", R,
     '    if mobile and len(text) == 9 and text.startswith("5"):', "    if False:"),
    ("Datetime not converted to date", R, "    if isinstance(value, dt.datetime):\n        return value.date()",
     "    if False:\n        return value.date()"),
    ("DD/MM/YYYY not accepted", R, 'DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%Y-%m-%d %H:%M:%S")',
     'DATE_FORMATS = ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S")'),
    ("Bad date silently blank", R, "    raise ValueError(text)\n\n\ndef as_decimal", "    return None\n\n\ndef as_decimal"),
    ("Thousands separators break numbers", R, '    text = as_text(value).replace(",", "")', "    text = as_text(value)"),
    ("Garbage number accepted", R, "        raise ValueError(text) from exc", "        return None"),
    ("NaN accepted", R, "    if not number.is_finite():", "    if False:"),
    # --- importers ---
    ("File with errors reported ok", I, "        return bool(self.objects) and not self.errors",
     "        return bool(self.objects)"),
    ("Empty file ok", I, '            report.errors.append(_("The file has no data rows."))\n            return report',
     "            return report"),
    ("Missing columns ignored", I, "        if missing:", "        if False:"),
    ("Row numbers off by one", I, "FIRST_DATA_ROW = 2", "FIRST_DATA_ROW = 1"),
    ("Model validation skipped", I, "                obj.full_clean(exclude=[*self.exclude, *problems.columns])",
     "                pass"),
    ("Duplicates inside file allowed", I, "                if key in seen:", "                if False:"),
    ("Blank keys treated as duplicates", I, "                if not all(key[1]):\n                    continue",
     "                if False:\n                    continue"),
    ("Save allowed with errors", I, "        if not report.ok:\n            raise ValueError",
     "        if False:\n            raise ValueError"),
    ("Partial import on failure", I, "        with transaction.atomic():\n            for obj in report.objects:",
     "        if True:\n            for obj in report.objects:"),
    ("Labels not accepted for choices", I,
     "        if wanted in names:", "        if wanted == str(code).casefold():"),
    ("Blank choice not defaulted", I, "    if not text:\n        return default", "    if not text:\n        raise ValueError(text)"),
    ("IBAN not normalised", I, '        values["iban"] = normalize_iban(self.text(row, out, problems, "iban"))',
     '        values["iban"] = self.text(row, out, problems, "iban")'),
    ("Employee mobile zero not restored", I,
     '        values["mobile"] = self.text(row, out, problems, "mobile", mobile=True)\n        values["iban"]',
     '        values["mobile"] = self.text(row, out, problems, "mobile")\n        values["iban"]'),
    ("Unknown department silently ignored", I, "        if department is None:\n            problems.add",
     "        if False:\n            problems.add"),
    ("Department by name not found", I,
     "                      or Department.objects.filter(name_en__iexact=text).first())", "                      )"),
    ("Existing customer mobile allowed", I,
     "        if obj.mobile and Customer.objects.filter(mobile=obj.mobile).exists():", "        if False:"),
    ("Unknown employee for salary crashes", I, "        if employee is None:\n            problems.add",
     "        if False:\n            problems.add"),
    ("Blank allowances stay empty", I, "            values[column] = ZERO if amount is None else amount",
     "            values[column] = amount"),
    ("Preview flags no bad rows", I, "            (number, [row[c] for c in self.columns], number in self.error_rows)",
     "            (number, [row[c] for c in self.columns], False)"),
    # --- views / form ---
    ("No size limit", F, "        if uploaded.size > MAX_BYTES:", "        if False:"),
    ("Upload without permission", V, "    if not request.user.has_perm(importer.permission):\n        raise PermissionDenied",
     "    if False:\n        raise PermissionDenied"),
    ("Index lists everything", V,
     "    allowed = [i for i in IMPORTERS.values() if request.user.has_perm(i.permission)]",
     "    allowed = list(IMPORTERS.values())"),
    ("Index open to everyone", V, "    if not allowed:\n        raise PermissionDenied", "    if False:\n        raise PermissionDenied"),
    ("Bad file crashes", V, "        except ImportFileError as exc:", "        except KeyError as exc:"),
    ("Failed preview keeps old rows", V, "                request.session.pop(_session_key(kind), None)",
     "                pass"),
    ("Confirm not revalidated", V, "    if not report.ok:\n        messages.error", "    if False:\n        messages.error"),
    ("Confirm accepts GET", V, "@login_required\n@require_POST\ndef confirm", "@login_required\ndef confirm"),
    ("Template has no example row", V,
     '    sheet.append([importer.example.get(c, "") for c in importer.columns])\n', ""),
    ("Confirm button shown for bad files", T, "{% if report.ok %}\n<form", "{% if report %}\n<form"),
    ("Sidebar link for everyone", B,
     "      {% if perms.hr.add_employee or perms.customers.add_customer or perms.payroll.add_salarystructure %}\n      <a href=\"{% url 'dataimport:index' %}\"",
     "      {% if True %}\n      <a href=\"{% url 'dataimport:index' %}\""),
]
```

### dataimport/tests/test_importers.py

| Field | Value |
| --- | --- |
| Bytes | 9704 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: validating and saving employees, customers and salaries."""

import datetime as dt
from decimal import Decimal as D

import pytest

from customers.models import Customer
from customers.tests.factories import CustomerFactory
from dataimport.importers import IMPORTERS
from dataimport.tests.helpers import EMPLOYEE_HEADERS, employee_row
from hr.models import Employee
from hr.tests.factories import DepartmentFactory, EmployeeFactory
from payroll.models import SalaryStructure

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def ops():
    return DepartmentFactory(code="OPS", name_en="Operations")


def as_dicts(headers, rows):
    return [dict(zip(headers, r)) for r in rows]


def check(kind, headers, rows):
    return IMPORTERS[kind].validate(as_dicts(headers, rows))


# --- employees -------------------------------------------------------------------

def test_valid_employees_import(ops):
    report = check("employees", EMPLOYEE_HEADERS, [
        employee_row(),
        employee_row(first_name="Sara", nationality="SA", id_number="1123456789", gender="F",
                     mobile="0598765432", department=""),
    ])
    assert report.ok and report.errors == []
    created = IMPORTERS["employees"].save(report)
    assert created == 2
    a = Employee.objects.get(id_number="2123456789")
    assert (a.department, a.employee_no.startswith("EMP-")) == (ops, True)
    assert Employee.objects.get(id_number="1123456789").department is None


def test_row_errors_name_the_row_and_column():
    report = check("employees", EMPLOYEE_HEADERS, [
        employee_row(),
        employee_row(id_number="2999999999", iban="SA0000000000000000000000", mobile="0598765432"),
    ])
    assert not report.ok
    assert any(e.startswith("Row 3: iban") for e in report.errors), report.errors


def test_saudi_with_iqama_number_rejected():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(nationality="SA", id_number="2123456789")])
    assert any("id_number" in e for e in report.errors)


def test_unknown_department_and_nationality():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(department="NOPE", nationality="Atlantis")])
    joined = " ".join(report.errors)
    assert "department" in joined and "nationality" in joined


def test_nationality_and_gender_by_name():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(nationality="India", gender="Male")])
    assert report.ok, report.errors


def test_bad_date_reported():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(hire_date="someday")])
    assert any("hire_date" in e for e in report.errors)


def test_duplicate_id_inside_the_file():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(), employee_row(mobile="0598765432")])
    assert any("Row 3: id_number" in e for e in report.errors)


def test_existing_employee_is_not_overwritten():
    EmployeeFactory(id_number="2123456789")
    report = check("employees", EMPLOYEE_HEADERS, [employee_row()])
    assert any("already exists" in e for e in report.errors)


def test_missing_required_column():
    report = IMPORTERS["employees"].validate([{"first_name": "A"}])
    assert not report.ok and any("Missing column" in e for e in report.errors)


def test_nothing_saved_when_any_row_is_invalid():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(), employee_row(id_number="bad")])
    with pytest.raises(ValueError):
        IMPORTERS["employees"].save(report)
    assert not Employee.objects.exists()


def test_empty_file_is_not_ok():
    report = IMPORTERS["employees"].validate([])
    assert not report.ok


# --- customers --------------------------------------------------------------------

CUSTOMER_HEADERS = ["name", "name_ar", "kind", "mobile", "email", "vat_number",
                    "building_number", "street", "district", "city", "postal_code"]


def test_customers_import():
    report = check("customers", CUSTOMER_HEADERS, [
        ["Riyadh Towers", "", "business", "0551000001", "", "300000000000003", "1234", "King Fahd Rd",
         "Olaya", "Riyadh", "12211"],
        ["Khalid", "", "individual", 551000002, "", "", "", "", "", "Riyadh", ""],
    ])
    assert report.ok, report.errors
    assert IMPORTERS["customers"].save(report) == 2
    assert Customer.objects.get(name="Khalid").mobile == "0551000002"


def test_business_with_vat_needs_address():
    report = check("customers", CUSTOMER_HEADERS, [
        ["Riyadh Towers", "", "business", "0551000001", "", "300000000000003", "", "", "", "Riyadh", ""],
    ])
    assert not report.ok and any("street" in e for e in report.errors)


def test_customer_with_existing_mobile_rejected():
    CustomerFactory(mobile="0551000001")
    report = check("customers", CUSTOMER_HEADERS, [
        ["Dup", "", "individual", "0551000001", "", "", "", "", "", "", ""],
    ])
    assert any("already exists" in e for e in report.errors)


def test_unknown_customer_kind():
    report = check("customers", CUSTOMER_HEADERS, [["X", "", "company?", "0551000009", "", "", "", "", "", "", ""]])
    assert any("kind" in e for e in report.errors)


# --- salaries ---------------------------------------------------------------------

SALARY_HEADERS = ["id_number", "effective_from", "basic", "housing", "transport", "other"]


def test_salaries_import():
    emp = EmployeeFactory(id_number="2123456789")
    report = check("salaries", SALARY_HEADERS, [["2123456789", "2024-01-01", 4000, "1,000", 400, ""]])
    assert report.ok, report.errors
    IMPORTERS["salaries"].save(report)
    s = SalaryStructure.objects.get(employee=emp)
    assert (s.basic, s.housing, s.transport, s.other) == (D("4000"), D("1000"), D("400"), D("0"))


def test_salary_for_unknown_employee():
    report = check("salaries", SALARY_HEADERS, [["2000000000", "2024-01-01", 4000, 0, 0, 0]])
    assert report.errors == ["Row 2: id_number — No employee with this ID / iqama number."]


def test_salary_duplicate_effective_date():
    from payroll.tests.factories import SalaryStructureFactory

    emp = EmployeeFactory(id_number="2123456789")
    SalaryStructureFactory(employee=emp, effective_from=dt.date(2024, 1, 1))
    report = check("salaries", SALARY_HEADERS, [["2123456789", "2024-01-01", 4000, 0, 0, 0]])
    assert any("already exists" in e for e in report.errors)


def test_salary_bad_number():
    EmployeeFactory(id_number="2123456789")
    report = check("salaries", SALARY_HEADERS, [["2123456789", "2024-01-01", "lots", 0, 0, 0]])
    assert any("basic" in e for e in report.errors)


def test_preview_rows_are_json_friendly():
    import json

    report = check("employees", EMPLOYEE_HEADERS, [employee_row()])
    json.dumps(report.rows)      # stored in the session between preview and confirm


def test_customer_kind_defaults_to_individual_and_accepts_labels():
    report = check("customers", CUSTOMER_HEADERS, [
        ["Khalid", "", "", "0551000002", "", "", "", "", "", "", ""],
        ["Riyadh Towers", "", "Business", "0551000003", "", "", "", "", "", "", ""],
        ["Arabic", "", "فرد", "0551000004", "", "", "", "", "", "", ""],
    ])
    assert report.ok, report.errors
    assert [o.kind for o in report.objects] == ["individual", "business", "individual"]


def test_duplicate_mobile_inside_customer_file():
    report = check("customers", CUSTOMER_HEADERS, [
        ["A", "", "individual", "0551000002", "", "", "", "", "", "", ""],
        ["B", "", "individual", "551000002", "", "", "", "", "", "", ""],
    ])
    assert "Row 3: mobile — Same as row 2 in this file." in report.errors


def test_department_by_name_and_iban_spaces():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(department="operations")])
    assert report.ok, report.errors
    row = employee_row()
    iban = row[EMPLOYEE_HEADERS.index("iban")]
    spaced = check("employees", EMPLOYEE_HEADERS, [employee_row(iban=" ".join([iban[:4], iban[4:]]).lower())])
    assert spaced.ok, spaced.errors
    assert spaced.objects[0].iban == iban


def test_preview_table_marks_bad_rows():
    report = check("employees", EMPLOYEE_HEADERS, [
        employee_row(), employee_row(id_number="2999999990", hire_date="soon", mobile="0598765432"),
    ])
    (n1, v1, bad1), (n2, v2, bad2) = report.table
    assert (n1, bad1, n2, bad2) == (2, False, 3, True)
    assert v1[0] == "Ahmed" and v2[EMPLOYEE_HEADERS.index("hire_date")] == "soon"
    assert report.rows[0]["hire_date"] == "2022-02-01"


def test_salaries_revalidate_from_preview_rows():
    EmployeeFactory(id_number="2123456789")
    first = check("salaries", SALARY_HEADERS, [["2123456789", "01/01/2024", "4,000", "", "", ""]])
    again = IMPORTERS["salaries"].validate(first.rows)
    assert again.ok, again.errors
    assert again.objects[0].basic == D("4000")


def test_empty_file_message():
    assert IMPORTERS["employees"].validate([]).errors == ["The file has no data rows."]


def test_employee_mobile_leading_zero_restored():
    report = check("employees", EMPLOYEE_HEADERS, [employee_row(mobile=512345678)])
    assert report.ok, report.errors
    assert report.objects[0].mobile == "0512345678"


def test_failure_half_way_saves_nothing():
    report = check("employees", EMPLOYEE_HEADERS, [
        employee_row(), employee_row(id_number="2234567890", mobile="0598765432"),
    ])
    assert report.ok, report.errors
    EmployeeFactory(id_number="2234567890")          # appears between validate and save
    from django.db import IntegrityError

    with pytest.raises(IntegrityError):
        IMPORTERS["employees"].save(report)
    assert list(Employee.objects.values_list("id_number", flat=True)) == ["2234567890"]
```

### dataimport/tests/test_reading.py

| Field | Value |
| --- | --- |
| Bytes | 3856 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: reading spreadsheets and cleaning Excel's typical value problems."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile

from dataimport.reading import MAX_ROWS, ImportFileError, as_date, as_decimal, as_text, read_table
from dataimport.tests.helpers import csv_file, xlsx_file


def test_reads_xlsx_with_normalised_headers():
    rows = read_table(xlsx_file([["  First Name ", "ID Number"], ["Ahmed", 2123456789]]))
    assert rows == [{"first_name": "Ahmed", "id_number": 2123456789}]


def test_reads_csv_with_bom_and_arabic():
    rows = read_table(csv_file([["name", "name_ar"], ["Ahmed", "أحمد"]]))
    assert rows == [{"name": "Ahmed", "name_ar": "أحمد"}]


def test_empty_rows_are_skipped():
    rows = read_table(xlsx_file([["name"], ["A"], [None], [""], ["B"]]))
    assert [r["name"] for r in rows] == ["A", "B"]


def test_unsupported_file_type():
    with pytest.raises(ImportFileError):
        read_table(SimpleUploadedFile("data.pdf", b"%PDF"))


def test_corrupt_xlsx_is_reported_not_crashing():
    with pytest.raises(ImportFileError):
        read_table(SimpleUploadedFile("data.xlsx", b"not really excel"))


def test_too_many_rows():
    with pytest.raises(ImportFileError):
        read_table(csv_file([["name"]] + [[f"n{i}"] for i in range(MAX_ROWS + 1)]))


def test_file_without_header_row():
    with pytest.raises(ImportFileError):
        read_table(csv_file([]))


# --- value cleaning ------------------------------------------------------------------

@pytest.mark.parametrize(
    "value, expected",
    [
        (2045678904, "2045678904"),
        (2045678904.0, "2045678904"),          # Excel stores IDs as floats
        ("  text  ", "text"),
        (None, ""),
        (D("12.50"), "12.50"),
    ],
)
def test_as_text(value, expected):
    assert as_text(value) == expected


def test_as_text_restores_mobile_leading_zero():
    assert as_text(512345678, mobile=True) == "0512345678"
    assert as_text("0512345678", mobile=True) == "0512345678"


@pytest.mark.parametrize(
    "value, expected",
    [
        (dt.datetime(2024, 1, 31, 0, 0), dt.date(2024, 1, 31)),
        (dt.date(2024, 1, 31), dt.date(2024, 1, 31)),
        ("2024-01-31", dt.date(2024, 1, 31)),
        ("31/01/2024", dt.date(2024, 1, 31)),
        ("", None),
        (None, None),
    ],
)
def test_as_date(value, expected):
    assert as_date(value) == expected


@pytest.mark.parametrize("bad", ["31-31-2024", "yesterday", "2024/13/01"])
def test_as_date_rejects_garbage(bad):
    with pytest.raises(ValueError):
        as_date(bad)


@pytest.mark.parametrize("value, expected", [(5000, D("5000")), ("1,250.50", D("1250.50")), ("", None), (None, None)])
def test_as_decimal(value, expected):
    assert as_decimal(value) == expected


def test_as_decimal_rejects_garbage():
    with pytest.raises(ValueError):
        as_decimal("five thousand")


def test_csv_saved_by_arabic_windows_excel():
    data = "name,name_ar\r\nAhmed,أحمد\r\n".encode("cp1256")
    rows = read_table(SimpleUploadedFile("data.csv", data))
    assert rows == [{"name": "Ahmed", "name_ar": "أحمد"}]


@pytest.mark.parametrize("bad", ["NaN", "Infinity"])
def test_as_decimal_rejects_non_finite(bad):
    with pytest.raises(ValueError):
        as_decimal(bad)


def test_exactly_max_rows_is_allowed():
    rows = read_table(csv_file([["name"]] + [[f"n{i}"] for i in range(MAX_ROWS)]))
    assert len(rows) == MAX_ROWS


def test_whitespace_only_rows_are_skipped():
    rows = read_table(csv_file([["name", "city"], ["A", "Riyadh"], ["   ", " "], ["B", ""]]))
    assert [r["name"] for r in rows] == ["A", "B"]


def test_blank_header_cells_are_not_a_header():
    with pytest.raises(ImportFileError):
        read_table(csv_file([["", " "], ["A", "B"]]))
```

### dataimport/tests/test_views.py

| Field | Value |
| --- | --- |
| Bytes | 5910 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: upload -> preview -> confirm, templates, permissions."""

import io

import pytest
from django.urls import reverse
from openpyxl import load_workbook

from dataimport.tests.helpers import EMPLOYEE_HEADERS, csv_file, employee_row, xlsx_file
from hr.models import Employee
from hr.tests.factories import DepartmentFactory

pytestmark = pytest.mark.django_db

INDEX = reverse("dataimport:index")


def upload_url(kind):
    return reverse("dataimport:upload", args=[kind])


@pytest.fixture(autouse=True)
def ops():
    return DepartmentFactory(code="OPS")


@pytest.fixture
def hr(client_with_perms):
    return client_with_perms("view_employee", "add_employee")


def test_index_lists_only_permitted_imports(hr):
    html = hr.get(INDEX).content.decode()
    assert upload_url("employees") in html
    assert upload_url("customers") not in html


def test_index_requires_some_import_permission(viewer_client):
    assert viewer_client.get(INDEX).status_code == 403


def test_upload_requires_permission_for_that_kind(hr):
    assert hr.get(upload_url("customers")).status_code == 403


def test_unknown_kind_404(hr):
    assert hr.get(upload_url("spaceships")).status_code == 404


def test_upload_shows_preview(hr):
    response = hr.post(upload_url("employees"), {"file": xlsx_file([EMPLOYEE_HEADERS, employee_row()])})
    assert response.status_code == 200
    assert response.context["report"].ok
    assert "Ahmed" in response.content.decode()
    assert not Employee.objects.exists()               # nothing saved yet


def test_upload_with_errors_shows_them_and_no_confirm(hr):
    response = hr.post(upload_url("employees"),
                       {"file": csv_file([EMPLOYEE_HEADERS, employee_row(iban="SA00")])})
    html = response.content.decode()
    assert not response.context["report"].ok
    assert "Row 2: iban" in html
    assert reverse("dataimport:confirm", args=["employees"]) not in html


def test_bad_file_shows_message(hr):
    from django.core.files.uploadedfile import SimpleUploadedFile

    response = hr.post(upload_url("employees"), {"file": SimpleUploadedFile("x.pdf", b"%PDF")})
    assert response.status_code == 200 and response.context["form"].errors


def test_confirm_imports_the_previewed_rows(hr):
    hr.post(upload_url("employees"), {"file": xlsx_file([EMPLOYEE_HEADERS, employee_row()])})
    response = hr.post(reverse("dataimport:confirm", args=["employees"]))
    assert response.status_code == 302
    assert Employee.objects.count() == 1


def test_confirm_without_preview_does_nothing(hr):
    response = hr.post(reverse("dataimport:confirm", args=["employees"]), follow=True)
    assert not Employee.objects.exists()
    assert any(m.level_tag == "error" for m in response.context["messages"])


def test_confirm_revalidates(hr):
    from hr.tests.factories import EmployeeFactory

    hr.post(upload_url("employees"), {"file": xlsx_file([EMPLOYEE_HEADERS, employee_row()])})
    EmployeeFactory(id_number="2123456789")              # created by someone else meanwhile
    response = hr.post(reverse("dataimport:confirm", args=["employees"]), follow=True)
    assert Employee.objects.count() == 1
    assert any(m.level_tag == "error" for m in response.context["messages"])


def test_confirm_requires_post(hr):
    assert hr.get(reverse("dataimport:confirm", args=["employees"])).status_code == 405


def test_template_download_is_an_xlsx_with_headers(hr):
    response = hr.get(reverse("dataimport:template", args=["employees"]))
    assert "attachment" in response["Content-Disposition"]
    wb = load_workbook(io.BytesIO(response.content))
    headers = [c.value for c in wb.active[1]]
    assert headers == EMPLOYEE_HEADERS
    assert wb.active.max_row == 2                       # one example row
    example = [c.value for c in wb.active[2]]
    assert example[:2] == ["Ahmed", "Khan"]


def test_sidebar_link(hr):
    assert INDEX in hr.get(reverse("home")).content.decode()


def test_sidebar_hides_link_without_permission(viewer_client):
    assert INDEX not in viewer_client.get(reverse("home")).content.decode()


def test_file_over_size_limit(hr, settings):
    from django.core.files.uploadedfile import SimpleUploadedFile

    from dataimport.reading import MAX_BYTES

    big = SimpleUploadedFile("big.csv", b"a" * (MAX_BYTES + 1))
    response = hr.post(upload_url("employees"), {"file": big})
    assert "file" in response.context["form"].errors
    assert response.context["report"] is None


def test_customers_flow_redirects_to_customer_list(client_with_perms):
    c = client_with_perms("view_customer", "add_customer")
    rows = [["name", "mobile"], ["Khalid", "0551000002"]]
    preview = c.post(upload_url("customers"), {"file": csv_file(rows)})
    assert preview.context["report"].ok
    response = c.post(reverse("dataimport:confirm", args=["customers"]), follow=True)
    assert response.redirect_chain[-1][0] == reverse("customers:list")
    assert "Imported 1 record." in response.content.decode()


def test_failed_preview_clears_an_older_good_one(hr):
    hr.post(upload_url("employees"), {"file": xlsx_file([EMPLOYEE_HEADERS, employee_row()])})
    hr.post(upload_url("employees"), {"file": xlsx_file([EMPLOYEE_HEADERS, employee_row(iban="SA00")])})
    hr.post(reverse("dataimport:confirm", args=["employees"]))
    assert not Employee.objects.exists()


@pytest.mark.parametrize("kind", ["employees", "customers", "salaries"])
def test_template_example_row_imports_cleanly(kind):
    """The example row in each template must itself pass validation."""
    from dataimport.importers import IMPORTERS
    from hr.tests.factories import EmployeeFactory

    if kind == "salaries":
        EmployeeFactory(id_number="2123456789")      # the salary example refers to this employee
    importer = IMPORTERS[kind]
    report = importer.validate([dict(importer.example)])
    assert report.ok, report.errors
```

### expenses/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### expenses/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 1357 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import datetime as dt
from decimal import Decimal

import factory
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile

from expenses.models import Expense, ExpenseCategory


def receipt_file(name="receipt.pdf", content=b"%PDF-1.4 test receipt"):
    return SimpleUploadedFile(name, content, content_type="application/pdf")


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = get_user_model()
        django_get_or_create = ("username",)

    username = factory.Sequence(lambda n: f"user{n}")


class ExpenseCategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = ExpenseCategory
        django_get_or_create = ("code",)

    code = factory.Sequence(lambda n: f"CAT{n}")
    name_en = factory.Sequence(lambda n: f"Category {n}")


class ExpenseFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Expense

    date = dt.date(2026, 1, 15)
    category = factory.SubFactory(ExpenseCategoryFactory)
    description = "Diesel for service van"
    vendor_name = "Aldrees"
    vendor_vat_number = "300000000000003"
    total = Decimal("115.00")
    vat_rate = Decimal("15")
    payment_method = Expense.PaymentMethod.CASH
    created_by = factory.SubFactory(UserFactory)
    receipt = factory.LazyFunction(receipt_file)
```

### expenses/tests/mutations.py

| Field | Value |
| --- | --- |
| Bytes | 5778 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Deliberate bugs for tools/break_check.py: (title, file, original, broken)."""

VAL = "expenses/validators.py"
MODELS = "expenses/models.py"
SVC = "expenses/services.py"
VIEWS = "expenses/views.py"
ADMIN = "expenses/admin.py"

MUTATIONS = [
    # --- validators ---
    ("VAT number may start with any digit", "core/validators.py",
     r'_VAT_NUMBER_RE = re.compile(r"^3\d{13}3$")', r'_VAT_NUMBER_RE = re.compile(r"^\d{14}3$")'),
    ("VAT number may end with any digit", "core/validators.py",
     r'_VAT_NUMBER_RE = re.compile(r"^3\d{13}3$")', r'_VAT_NUMBER_RE = re.compile(r"^3\d{14}$")'),
    ("VAT computed on the inclusive total", VAL,
     "vat = money(total * rate / (100 + rate))", "vat = money(total * rate / 100)"),
    ("Excl. amount not derived from total", VAL,
     "    return total - vat, vat", "    return total, vat"),
    ("Any file type accepted as receipt", VAL,
     "    if Path(file.name).suffix.lower() not in ALLOWED_RECEIPT_EXTENSIONS:",
     "    if False:"),
    ("Receipt extension check is case-sensitive", VAL,
     "Path(file.name).suffix.lower()", "Path(file.name).suffix"),
    ("No receipt size limit", VAL,
     "    if file.size > MAX_RECEIPT_BYTES:", "    if False:"),
    # --- models ---
    ("VAT claimed without vendor VAT number", MODELS,
     "        if self.vat_rate and not self.vendor_vat_number:", "        if False:"),
    ("Future-dated expenses allowed", MODELS,
     "        if self.date and self.date > timezone.localdate():", "        if False:"),
    ("Zero total allowed", MODELS,
     'validators=[MinValueValidator(Decimal("0.01"))],', "validators=[],"),
    ("Approved expense can be saved", MODELS,
     "    def save(self, *args, **kwargs):\n        self._ensure_unlocked()\n",
     "    def save(self, *args, **kwargs):\n"),
    ("Approved expense can be deleted", MODELS,
     "    def delete(self, *args, **kwargs):\n        self._ensure_unlocked()\n",
     "    def delete(self, *args, **kwargs):\n"),
    ("VAT not recalculated on save", MODELS,
     "        if self.total is not None:\n            self.amount_excl_vat",
     "        if self.total is not None and not self.pk:\n            self.amount_excl_vat"),
    ("Expense number without zero padding", MODELS,
     'return f"EXP-{value:05d}"', 'return f"EXP-{value}"'),
    ("for_month ignores month", MODELS,
     "return self.filter(date__year=year, date__month=month)", "return self.filter(date__year=year)"),
    ("Search ignores expense number", MODELS,
     "                Q(number__icontains=term)\n                | ", "                "),
    ("Totals: VAT summed from totals", MODELS,
     'vat=Sum("vat_amount")', 'vat=Sum("total")'),
    ("by_category sorted by name only", MODELS,
     '.order_by("-amount", "category__name_en")', '.order_by("category__name_en")'),
    # --- services ---
    ("Submit without receipt", SVC, "    if not e.receipt:", "    if False:"),
    ("Submitted expense can be submitted again", SVC,
     "    if not e.is_editable:\n        raise ValidationError(_(\"Only draft",
     "    if False:\n        raise ValidationError(_(\"Only draft"),
    ("Draft can be approved", SVC,
     "        raise ValidationError(_(\"Only submitted expenses can be approved.\"))",
     "        pass"),
    ("Own expense can be approved/rejected", SVC,
     "    if expense.created_by_id == user.pk:", "    if False:"),
    ("Reject without reason", SVC, "    if not reason:", "    if False:"),
    ("Resubmit keeps the old decision", SVC,
     "    e.decided_by = None\n    e.decided_at = None\n", ""),
    ("Approver not recorded", SVC,
     "    e.status = Expense.Status.APPROVED\n    e.decided_by = user\n",
     "    e.status = Expense.Status.APPROVED\n"),
    # --- views ---
    ("Status filter ignored", VIEWS,
     "        qs = qs.filter(status=status)", "        pass"),
    ("Month 13 accepted", VIEWS,
     "return (year, month) if 1 <= month <= 12 else None", "return (year, month)"),
    ("Creator not recorded", VIEWS,
     "        expense.created_by = request.user\n", "        expense.created_by_id = 1\n"),
    ("Submitted expense editable", VIEWS,
     "    if not expense.is_editable:\n        return render", "    if False:\n        return render"),
    ("Anyone can submit others' expenses", VIEWS,
     "        raise PermissionDenied\n", "        pass\n"),
    ("Clerk can approve", VIEWS,
     '@permission_required("expenses.approve_expense", raise_exception=True)\ndef expense_approve',
     '@permission_required("expenses.view_expense", raise_exception=True)\ndef expense_approve'),
    ("Receipt download without permission", VIEWS,
     '@permission_required("expenses.view_expense", raise_exception=True)\ndef expense_receipt',
     "def expense_receipt"),
    ("Missing receipt file crashes", VIEWS,
     "    except FileNotFoundError as exc:\n        raise Http404 from exc\n",
     "    except KeyError as exc:\n        raise Http404 from exc\n"),
    # --- admin ---
    ("Admin can delete approved expense", ADMIN,
     "        if obj is not None and obj.status == Expense.Status.APPROVED:", "        if False:"),
    ("Admin bulk delete enabled", ADMIN, '        actions.pop("delete_selected", None)\n', ""),
    # --- dashboard & sidebar (tested from expenses tests) ---
    ("Dashboard expense card without permission", "core/views.py",
     'context["show_expenses"] = user.has_perm("expenses.view_expense")',
     'context["show_expenses"] = True'),
    ("Dashboard counts unapproved expenses", "core/views.py",
     "month_expenses=Expense.objects.approved().for_month(", "month_expenses=Expense.objects.for_month("),
    ("Sidebar shows Expenses without permission", "templates/base.html",
     "      {% if perms.expenses.view_expense %}\n", "      {% if True %}\n"),
]
```

### expenses/tests/test_models.py

| Field | Value |
| --- | --- |
| Bytes | 4207 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: Expense model rules, numbering, locking, querysets, seeds."""

import datetime as dt
import re
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from expenses.models import Expense, ExpenseCategory, ExpenseLocked
from expenses.tests.factories import ExpenseCategoryFactory, ExpenseFactory

pytestmark = pytest.mark.django_db


def clean_errors(expense):
    with pytest.raises(ValidationError) as exc:
        expense.full_clean()
    return exc.value.message_dict


def test_default_categories_are_seeded():
    codes = set(ExpenseCategory.objects.values_list("code", flat=True))
    assert {"RENT", "VEHICLE", "MATERIALS", "GOVT", "OTHER"} <= codes


def test_number_is_generated_sequentially():
    first, second = ExpenseFactory(), ExpenseFactory()
    assert re.fullmatch(r"EXP-\d{5}", first.number)
    assert int(second.number[4:]) == int(first.number[4:]) + 1


def test_number_does_not_change_on_resave():
    e = ExpenseFactory()
    original = e.number
    e.description = "Changed"
    e.save()
    assert e.number == original


def test_vat_is_split_on_save():
    e = ExpenseFactory(total=D("115.00"), vat_rate=D("15"))
    e.refresh_from_db()
    assert (e.amount_excl_vat, e.vat_amount) == (D("100.00"), D("15.00"))


def test_vat_recalculated_when_total_changes():
    e = ExpenseFactory(total=D("115.00"))
    e.total = D("230.00")
    e.save()
    assert e.vat_amount == D("30.00")


def test_vat_requires_vendor_vat_number():
    e = ExpenseFactory.build(vat_rate=D("15"), vendor_vat_number="")
    e.category.save()
    e.created_by.save()
    assert "vendor_vat_number" in clean_errors(e)


def test_zero_vat_does_not_need_vendor_vat_number():
    e = ExpenseFactory(vat_rate=D("0"), vendor_vat_number="")
    e.full_clean()


def test_future_date_rejected():
    e = ExpenseFactory()
    e.date = timezone.localdate() + dt.timedelta(days=1)
    assert "date" in clean_errors(e)


def test_total_must_be_positive():
    e = ExpenseFactory()
    e.total = D("0")
    assert "total" in clean_errors(e)


def test_changes_are_audited():
    e = ExpenseFactory()
    e.description = "Changed"
    e.save()
    assert e.history.count() == 2


# --- locking -----------------------------------------------------------------

@pytest.fixture
def approved():
    e = ExpenseFactory()
    Expense.objects.filter(pk=e.pk).update(status=Expense.Status.APPROVED)
    e.refresh_from_db()
    return e


def test_approved_expense_cannot_be_saved(approved):
    approved.total = D("1")
    with pytest.raises(ExpenseLocked):
        approved.save()


def test_approved_expense_cannot_be_deleted(approved):
    with pytest.raises(ExpenseLocked):
        approved.delete()
    assert Expense.objects.filter(pk=approved.pk).exists()


def test_draft_expense_can_be_deleted():
    e = ExpenseFactory()
    e.delete()
    assert not Expense.objects.exists()


# --- querysets ---------------------------------------------------------------

def test_for_month():
    jan = ExpenseFactory(date=dt.date(2026, 1, 31))
    ExpenseFactory(date=dt.date(2026, 2, 1))
    assert list(Expense.objects.for_month(2026, 1)) == [jan]


def test_totals():
    ExpenseFactory(total=D("115.00"))
    ExpenseFactory(total=D("50.00"), vat_rate=D("0"), vendor_vat_number="")
    t = Expense.objects.totals()
    assert t == {"count": 2, "total": D("165.00"), "vat": D("15.00"), "excl": D("150.00")}


def test_totals_of_empty_queryset_are_zero():
    assert Expense.objects.none().totals()["total"] == D("0")


def test_by_category_sorted_by_amount():
    fuel = ExpenseCategoryFactory(code="FUELX", name_en="Fuel")
    rent = ExpenseCategoryFactory(code="RENTX", name_en="Rent")
    ExpenseFactory(category=fuel, total=D("100"))
    ExpenseFactory(category=fuel, total=D("50"))
    ExpenseFactory(category=rent, total=D("1000"))

    rows = list(Expense.objects.by_category())

    assert [(r["category__name_en"], r["amount"]) for r in rows] == [
        ("Rent", D("1000.00")),
        ("Fuel", D("150.00")),
    ]


def test_str():
    e = ExpenseFactory(description="Diesel")
    assert str(e) == f"{e.number} - Diesel"
```

### expenses/tests/test_services.py

| Field | Value |
| --- | --- |
| Bytes | 2808 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: expense approval workflow."""

import pytest
from django.core.exceptions import ValidationError

from expenses.models import Expense, ExpenseLocked
from expenses.services import approve, reject, submit
from expenses.tests.factories import ExpenseFactory, UserFactory

pytestmark = pytest.mark.django_db


@pytest.fixture
def approver():
    return UserFactory(username="approver")


@pytest.fixture
def submitted():
    e = ExpenseFactory()
    submit(e, e.created_by)
    return e


def test_submit_moves_draft_to_submitted():
    e = ExpenseFactory()
    submit(e, e.created_by)
    e.refresh_from_db()
    assert e.status == Expense.Status.SUBMITTED
    assert e.submitted_at is not None


def test_submit_requires_receipt():
    e = ExpenseFactory(receipt="")
    with pytest.raises(ValidationError) as exc:
        submit(e, e.created_by)
    assert "receipt" in exc.value.message_dict


def test_cannot_submit_twice(submitted):
    with pytest.raises(ValidationError):
        submit(submitted, submitted.created_by)


def test_approve(submitted, approver):
    approve(submitted, approver)
    submitted.refresh_from_db()
    assert submitted.status == Expense.Status.APPROVED
    assert submitted.decided_by == approver
    assert submitted.decided_at is not None


def test_cannot_approve_own_expense(submitted):
    with pytest.raises(ValidationError):
        approve(submitted, submitted.created_by)


def test_cannot_approve_draft(approver):
    with pytest.raises(ValidationError):
        approve(ExpenseFactory(), approver)


def test_cannot_approve_twice(submitted, approver):
    approve(submitted, approver)
    with pytest.raises((ValidationError, ExpenseLocked)):
        approve(submitted, approver)


def test_reject_needs_reason(submitted, approver):
    with pytest.raises(ValidationError):
        reject(submitted, approver, reason="   ")


def test_reject(submitted, approver):
    reject(submitted, approver, reason="Receipt unreadable")
    submitted.refresh_from_db()
    assert submitted.status == Expense.Status.REJECTED
    assert submitted.rejection_reason == "Receipt unreadable"
    assert submitted.decided_by == approver


def test_cannot_reject_own_expense(submitted):
    with pytest.raises(ValidationError):
        reject(submitted, submitted.created_by, reason="no")


def test_resubmit_after_rejection_clears_reason(submitted, approver):
    reject(submitted, approver, reason="Wrong amount")
    submit(submitted, submitted.created_by)
    submitted.refresh_from_db()
    assert submitted.status == Expense.Status.SUBMITTED
    assert submitted.rejection_reason == ""
    assert submitted.decided_by is None


def test_cannot_reject_draft(approver):
    with pytest.raises(ValidationError):
        reject(ExpenseFactory(), approver, reason="no")
```

### expenses/tests/test_validators.py

| Field | Value |
| --- | --- |
| Bytes | 2425 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: VAT split and Saudi-specific validators (no database)."""

from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile

from expenses.validators import (
    MAX_RECEIPT_BYTES,
    split_vat,
    validate_receipt_file,
    validate_saudi_vat_number,
)


# --- VAT split (receipts show the VAT-inclusive total) -----------------------------

@pytest.mark.parametrize(
    "total, rate, excl, vat",
    [
        (D("115"), D("15"), D("100.00"), D("15.00")),
        (D("10"), D("15"), D("8.70"), D("1.30")),       # 1.3043 -> 1.30
        (D("100"), D("0"), D("100.00"), D("0.00")),
        (D("0.01"), D("15"), D("0.01"), D("0.00")),
    ],
)
def test_split_vat(total, rate, excl, vat):
    assert split_vat(total, rate) == (excl, vat)


@pytest.mark.parametrize("total", [D("0.01"), D("9.99"), D("1234.56"), D("99999.99")])
def test_split_vat_parts_always_add_up_to_total(total):
    excl, vat = split_vat(total, D("15"))
    assert excl + vat == total


# --- Saudi VAT registration number ---------------------------------------------------

def test_valid_vat_number():
    validate_saudi_vat_number("300000000000003")
    validate_saudi_vat_number("312345678900003")


@pytest.mark.parametrize(
    "bad",
    [
        "200000000000003",    # must start with 3
        "300000000000002",    # must end with 3
        "30000000000003",     # 14 digits
        "3000000000000003",   # 16 digits
        "30000000000000A",
        "",
    ],
)
def test_invalid_vat_number(bad):
    with pytest.raises(ValidationError):
        validate_saudi_vat_number(bad)


# --- Receipt upload ----------------------------------------------------------------

@pytest.mark.parametrize("name", ["bill.pdf", "photo.JPG", "scan.jpeg", "shot.png"])
def test_allowed_receipt_types(name):
    validate_receipt_file(SimpleUploadedFile(name, b"x"))


@pytest.mark.parametrize("name", ["virus.exe", "page.html", "notes.txt", "noext"])
def test_disallowed_receipt_types(name):
    with pytest.raises(ValidationError):
        validate_receipt_file(SimpleUploadedFile(name, b"x"))


def test_receipt_size_limit():
    validate_receipt_file(SimpleUploadedFile("ok.pdf", b"x" * MAX_RECEIPT_BYTES))
    with pytest.raises(ValidationError):
        validate_receipt_file(SimpleUploadedFile("big.pdf", b"x" * (MAX_RECEIPT_BYTES + 1)))
```

### expenses/tests/test_views.py

| Field | Value |
| --- | --- |
| Bytes | 10200 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: expense pages, uploads, workflow, protected receipts."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from expenses.models import Expense
from expenses.services import submit
from expenses.tests.factories import ExpenseCategoryFactory, ExpenseFactory, receipt_file

pytestmark = pytest.mark.django_db

LIST_URL = reverse("expenses:list")
CREATE_URL = reverse("expenses:create")
CLERK_PERMS = ("view_expense", "add_expense", "change_expense")


@pytest.fixture
def clerk(client_with_perms):
    """Enters expenses; cannot approve."""
    return client_with_perms(*CLERK_PERMS)


@pytest.fixture
def approver_client(django_user_model):
    from django.contrib.auth.models import Permission
    from django.test import Client

    user = django_user_model.objects.create_user("boss", password="[REDACTED:SECRET]")
    user.user_permissions.add(
        *Permission.objects.filter(codename__in=[*CLERK_PERMS, "approve_expense"])
    )
    c = Client()
    c.force_login(user)
    return c


def form_data(**overrides):
    data = {
        "date": "2026-01-15",
        "category": ExpenseCategoryFactory().pk,
        "description": "Copper pipes",
        "vendor_name": "Saco",
        "vendor_vat_number": "300000000000003",
        "invoice_number": "INV-77",
        "total": "230.00",
        "vat_rate": "15",
        "payment_method": "card",
        "receipt": receipt_file(),
    }
    data.update(overrides)
    return data


def url(name, e):
    return reverse(f"expenses:{name}", args=[e.pk])


# --- access ------------------------------------------------------------------

def test_list_requires_permission(viewer_client):
    assert viewer_client.get(LIST_URL).status_code == 403


def test_anonymous_redirected(client):
    assert client.get(LIST_URL).status_code == 302


# --- create ------------------------------------------------------------------

def test_create_with_receipt(clerk, settings):
    response = clerk.post(CREATE_URL, form_data())

    e = Expense.objects.get()
    assert response.status_code == 302
    assert response.url == url("detail", e)
    assert e.vat_amount == D("30.00")
    assert e.status == Expense.Status.DRAFT
    assert e.created_by.username == "custom_user"
    assert e.receipt.name.startswith("receipts/")
    assert str(settings.MEDIA_ROOT) in e.receipt.path


def test_create_rejects_bad_file_type(clerk):
    bad = SimpleUploadedFile("evil.exe", b"MZ", content_type="application/octet-stream")
    response = clerk.post(CREATE_URL, form_data(receipt=bad))
    assert "receipt" in response.context["form"].errors
    assert not Expense.objects.exists()


def test_create_rejects_vat_without_vendor_number(clerk):
    response = clerk.post(CREATE_URL, form_data(vendor_vat_number=""))
    assert "vendor_vat_number" in response.context["form"].errors


# --- list --------------------------------------------------------------------

def test_list_filters_and_totals(clerk):
    fuel = ExpenseCategoryFactory(code="FUELX", name_en="Fuel")
    ExpenseFactory(category=fuel, total=D("115"), date=dt.date(2026, 1, 5))
    ExpenseFactory(total=D("50"), vat_rate=D("0"), vendor_vat_number="", date=dt.date(2026, 1, 6))
    ExpenseFactory(category=fuel, total=D("999"), date=dt.date(2026, 2, 1))

    ctx = clerk.get(LIST_URL, {"month": "2026-01"}).context
    assert ctx["totals"]["total"] == D("165.00")
    assert ctx["totals"]["count"] == 2

    ctx = clerk.get(LIST_URL, {"month": "2026-01", "category": fuel.pk}).context
    assert ctx["totals"]["total"] == D("115.00")


def test_list_status_filter_and_search(clerk):
    a = ExpenseFactory(description="Diesel")
    b = ExpenseFactory(description="Paint")
    submit(a, a.created_by)

    assert [e.pk for e in clerk.get(LIST_URL, {"status": "submitted"}).context["expenses"]] == [a.pk]
    assert [e.pk for e in clerk.get(LIST_URL, {"q": "pain"}).context["expenses"]] == [b.pk]
    assert [e.pk for e in clerk.get(LIST_URL, {"q": b.number}).context["expenses"]] == [b.pk]


@pytest.mark.parametrize("bad", ["2026-13", "2026-00", "abc", "2026"])
def test_list_ignores_bad_month(clerk, bad):
    e = ExpenseFactory()
    response = clerk.get(LIST_URL, {"month": bad})
    assert response.status_code == 200
    # An invalid month is ignored (all expenses shown), not turned into an empty filter.
    assert [x.pk for x in response.context["expenses"]] == [e.pk]


# --- edit / submit -------------------------------------------------------------

def test_edit_draft(clerk):
    e = ExpenseFactory()
    data = form_data(description="Changed", receipt="")
    response = clerk.post(url("update", e), data)
    e.refresh_from_db()
    assert response.status_code == 302
    assert e.description == "Changed"
    assert e.receipt                       # existing receipt kept


def test_cannot_edit_submitted_expense(clerk):
    e = ExpenseFactory()
    submit(e, e.created_by)
    assert clerk.get(url("update", e)).status_code == 409


def test_submit_via_post(clerk):
    e = ExpenseFactory()
    clerk.post(url("submit", e))
    e.refresh_from_db()
    assert e.status == Expense.Status.SUBMITTED


def test_submit_without_receipt_shows_error(clerk):
    e = ExpenseFactory(receipt="")
    response = clerk.post(url("submit", e), follow=True)
    e.refresh_from_db()
    assert e.status == Expense.Status.DRAFT
    assert any(m.level_tag == "error" for m in response.context["messages"])


# --- approve / reject -----------------------------------------------------------

def test_clerk_cannot_approve(clerk):
    e = ExpenseFactory()
    submit(e, e.created_by)
    assert clerk.post(url("approve", e)).status_code == 403


def test_approver_approves(approver_client):
    e = ExpenseFactory()
    submit(e, e.created_by)
    approver_client.post(url("approve", e))
    e.refresh_from_db()
    assert e.status == Expense.Status.APPROVED


def test_approver_cannot_approve_own_expense(approver_client):
    approver_client.post(CREATE_URL, form_data())
    e = Expense.objects.get()
    approver_client.post(url("submit", e))

    response = approver_client.post(url("approve", e), follow=True)

    e.refresh_from_db()
    assert e.status == Expense.Status.SUBMITTED
    assert any(m.level_tag == "error" for m in response.context["messages"])


def test_reject_with_reason(approver_client):
    e = ExpenseFactory()
    submit(e, e.created_by)
    approver_client.post(url("reject", e), {"reason": "Duplicate"})
    e.refresh_from_db()
    assert e.status == Expense.Status.REJECTED
    assert e.rejection_reason == "Duplicate"


def test_approve_requires_post(approver_client):
    e = ExpenseFactory()
    assert approver_client.get(url("approve", e)).status_code == 405


# --- receipts are not public -----------------------------------------------------

def test_receipt_download_with_permission(clerk):
    e = ExpenseFactory(receipt=receipt_file(content=b"%PDF-secret"))
    response = clerk.get(url("receipt", e))
    assert response.status_code == 200
    assert b"".join(response.streaming_content) == b"%PDF-secret"


def test_receipt_download_requires_permission(viewer_client):
    e = ExpenseFactory()
    assert viewer_client.get(url("receipt", e)).status_code == 403


def test_receipt_404_when_missing(clerk):
    e = ExpenseFactory(receipt="")
    assert clerk.get(url("receipt", e)).status_code == 404


def test_media_files_are_not_served_publicly(client):
    e = ExpenseFactory()
    assert client.get("/media/" + e.receipt.name).status_code == 404


# --- detail, sidebar, dashboard, admin --------------------------------------------

def test_detail_page(clerk):
    e = ExpenseFactory(description="Diesel for van")
    html = clerk.get(url("detail", e)).content.decode()
    assert "Diesel for van" in html
    assert e.number in html


def test_sidebar_shows_expenses_with_permission(clerk):
    assert LIST_URL in clerk.get(reverse("home")).content.decode()


def test_sidebar_hides_expenses_without_permission(viewer_client):
    assert LIST_URL not in viewer_client.get(reverse("home")).content.decode()


def test_dashboard_expense_kpis(approver_client):
    from django.utils import timezone

    today = timezone.localdate()
    approved = ExpenseFactory(date=today, total=D("115"))
    submit(approved, approved.created_by)
    approver_client.post(url("approve", approved))
    pending = ExpenseFactory(date=today)
    submit(pending, pending.created_by)

    ctx = approver_client.get(reverse("home")).context

    assert ctx["show_expenses"] is True
    assert ctx["month_expenses"] == D("115.00")
    assert ctx["pending_expenses"] == 1


def test_admin_pages_load(admin_client):
    ExpenseFactory()
    assert admin_client.get(reverse("admin:expenses_expense_changelist")).status_code == 200
    assert admin_client.get(reverse("admin:expenses_expensecategory_changelist")).status_code == 200


def test_edit_form_renders(clerk):
    e = ExpenseFactory()
    response = clerk.get(url("update", e))
    assert response.status_code == 200
    assert 'name="total"' in response.content.decode()


def test_cannot_submit_someone_elses_expense_without_change_permission(client_with_perms):
    client = client_with_perms("view_expense", "add_expense")
    e = ExpenseFactory()   # created by another user
    assert client.post(url("submit", e)).status_code == 403


def test_receipt_missing_on_disk_gives_404_not_crash(clerk):
    import os

    e = ExpenseFactory()
    os.remove(e.receipt.path)
    assert clerk.get(url("receipt", e)).status_code == 404


def test_admin_cannot_delete_approved_expense(rf, admin_user):
    from django.contrib.admin.sites import site

    e = ExpenseFactory()
    Expense.objects.filter(pk=e.pk).update(status=Expense.Status.APPROVED)
    e.refresh_from_db()
    request = rf.get("/")
    request.user = admin_user
    model_admin = site._registry[Expense]

    assert model_admin.has_delete_permission(request, e) is False
    assert model_admin.has_delete_permission(request, ExpenseFactory()) is True
    assert "delete_selected" not in model_admin.get_actions(request)
```

### hr/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### hr/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 1551 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import datetime as dt

import factory
from django.utils import timezone

from hr.models import Department, Employee
from hr.validators import build_saudi_iban


def make_saudi_iban(bank: str = "80", account: str = "000000608010167519") -> str:
    return build_saudi_iban(bank, account)


class DepartmentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Department
        django_get_or_create = ("code",)

    code = factory.Sequence(lambda n: f"D{n:03d}")
    name_en = factory.Sequence(lambda n: f"Department {n}")
    name_ar = "قسم"


class EmployeeFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Employee

    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    name_ar = ""
    nationality = "IN"
    id_number = factory.Sequence(lambda n: f"2{n:09d}")
    id_expiry = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=365))
    passport_no = factory.Sequence(lambda n: f"P{n:07d}")
    passport_expiry = factory.LazyFunction(
        lambda: timezone.localdate() + dt.timedelta(days=730)
    )
    date_of_birth = dt.date(1990, 1, 1)
    gender = Employee.Gender.MALE
    department = factory.SubFactory(DepartmentFactory)
    job_title = "Technician"
    hire_date = dt.date(2020, 1, 1)
    termination_date = None
    status = Employee.Status.ACTIVE
    mobile = factory.Sequence(lambda n: f"05{n:08d}")
    email = ""
    bank_name = "Al Rajhi Bank"
    iban = factory.Sequence(lambda n: make_saudi_iban(account=f"{n:018d}"))
```

### hr/tests/mutations.py

| Field | Value |
| --- | --- |
| Bytes | 5699 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Deliberate bugs for tools/break_check.py: (title, file, original, broken)."""

MUTATIONS = [
    # --- validators ---
    (
        "IBAN checksum check removed",
        "hr/validators.py",
        "if not _SAUDI_IBAN_RE.match(iban) or not _iban_checksum_ok(iban):",
        "if not _SAUDI_IBAN_RE.match(iban):",
    ),
    (
        "Mobile accepts any 0XXXXXXXXX (not only 05)",
        "hr/validators.py",
        r'_SAUDI_MOBILE_RE = re.compile(r"^05\d{8}$")',
        r'_SAUDI_MOBILE_RE = re.compile(r"^0\d{9}$")',
    ),
    (
        "ID number accepts any first digit",
        "hr/validators.py",
        r'_ID_NUMBER_RE = re.compile(r"^[12]\d{9}$")',
        r'_ID_NUMBER_RE = re.compile(r"^\d{10}$")',
    ),
    # --- model rules ---
    (
        "Nationality/ID prefix rule ignores nationality",
        "hr/models.py",
        'expected = "1" if self.is_saudi else "2"',
        'expected = self.id_number[0]',
    ),
    (
        "Birth date may equal hire date (>= became >)",
        "hr/models.py",
        "self.date_of_birth >= self.hire_date",
        "self.date_of_birth > self.hire_date",
    ),
    (
        "Terminated without termination date allowed",
        "hr/models.py",
        "elif self.status == self.Status.TERMINATED and not self.termination_date:",
        "elif False:",
    ),
    (
        "Termination date allowed while Active",
        "hr/models.py",
        "if self.termination_date and self.status != self.Status.TERMINATED:",
        "if False:",
    ),
    (
        "IBAN not normalized on save",
        "hr/models.py",
        "        self.iban = normalize_iban(self.iban)\n",
        "",
    ),
    (
        "Employee no. without zero padding",
        "hr/models.py",
        'return f"EMP-{value:05d}"',
        'return f"EMP-{value}"',
    ),
    (
        "Department delete cascades to employees",
        "hr/models.py",
        "        on_delete=models.PROTECT,\n        related_name=\"employees\",",
        "        on_delete=models.SET_NULL,\n        related_name=\"employees\",",
    ),
    # --- querysets ---
    (
        "Search ignores last name",
        "hr/models.py",
        "                | Q(last_name__icontains=term)\n",
        "",
    ),
    (
        "Expiring docs include terminated employees",
        "hr/models.py",
        "            self.active()\n            .filter(Q(id_expiry__lte=cutoff)",
        "            self\n            .filter(Q(id_expiry__lte=cutoff)",
    ),
    (
        "Expiring docs ignore passport expiry",
        "hr/models.py",
        ".filter(Q(id_expiry__lte=cutoff) | Q(passport_expiry__lte=cutoff))",
        ".filter(Q(id_expiry__lte=cutoff))",
    ),
    (
        "Expiring docs sorted by iqama only",
        "hr/models.py",
        '.order_by("next_expiry", "employee_no")',
        '.order_by("id_expiry", "employee_no")',
    ),
    # --- views / access control ---
    (
        "Create view only needs view permission",
        "hr/views.py",
        '@permission_required("hr.add_employee", raise_exception=True)',
        '@permission_required("hr.view_employee", raise_exception=True)',
    ),
    (
        "Edit view only needs view permission",
        "hr/views.py",
        '@permission_required("hr.change_employee", raise_exception=True)',
        '@permission_required("hr.view_employee", raise_exception=True)',
    ),
    (
        "HTMX search returns the full page",
        "hr/views.py",
        "    if _is_htmx(request):\n        return render(request, \"hr/partials/employee_table.html\", context)\n",
        "",
    ),
    (
        "days param has no upper limit",
        "hr/views.py",
        "if not 1 <= days <= MAX_EXPIRY_WINDOW:",
        "if days < 1:",
    ),
    (
        "Detail page history not passed",
        "hr/views.py",
        '{"employee": employee, "history": list(history), "leave_balance"',
        '{"employee": employee, "history": [], "leave_balance"',
    ),
    # --- admin / forms / templates ---
    (
        "Admin allows deleting employees",
        "hr/admin.py",
        "        return False",
        "        return True",
    ),
    (
        "Date inputs lose ISO format",
        "hr/forms.py",
        'super().__init__(format="%Y-%m-%d", **kwargs)',
        "super().__init__(**kwargs)",
    ),
    (
        "HTMX loaded from CDN",
        "templates/base.html",
        "{% static 'vendor/htmx-2.0.4.min.js' %}",
        "https://unpkg.com/htmx.org@2.0.4",
    ),
    (
        "RTL direction not set for Arabic",
        "templates/base.html",
        '{% if BIDI %}rtl{% else %}ltr{% endif %}',
        "ltr",
    ),
    # --- UI redesign ---
    (
        "Form section drops the IBAN field",
        "hr/forms.py",
        '["mobile", "email", "bank_name", "iban"]',
        '["mobile", "email", "bank_name"]',
    ),
    (
        "Empty-state 'add first employee' shown without permission",
        "hr/templates/hr/partials/employee_table.html",
        "{% if perms.hr.add_employee %}",
        "{% if True %}",
    ),
    (
        "Avatar initials missing in list",
        "hr/templates/hr/partials/employee_table.html",
        '<span class="avatar">{{ emp.full_name|initials }}</span>',
        '<span class="avatar"></span>',
    ),
    (
        "Expiry badge colour ignores tone",
        "hr/templates/hr/partials/expiry_cell.html",
        '<span class="badge badge-{{ tone }}">',
        '<span class="badge badge-ok">',
    ),
    (
        "Expired documents shown as 'days left'",
        "hr/templates/hr/partials/expiry_cell.html",
        '{% if tone == "expired" %}{% with ago=left|absolute %}',
        '{% if False %}{% with ago=left|absolute %}',
    ),
]
```

### hr/tests/test_forms.py

| Field | Value |
| --- | --- |
| Bytes | 980 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: EmployeeForm rendering (no database)."""

import datetime as dt

import pytest
from django.utils import translation

from hr.forms import EmployeeForm
from hr.tests.factories import EmployeeFactory


@pytest.mark.parametrize("lang", ["en", "ar", "en-gb", "de"])
def test_date_inputs_always_render_iso_even_in_other_locales(lang):
    # Browsers' <input type="date"> accept only YYYY-MM-DD. en-gb / de would
    # otherwise localize to 01/02/2022 / 01.02.2022 and the field shows empty.
    emp = EmployeeFactory.build(hire_date=dt.date(2022, 2, 1))

    with translation.override(lang):
        html = str(EmployeeForm(instance=emp)["hire_date"])

    assert 'type="date"' in html
    assert 'value="2022-02-01"' in html


def test_sections_cover_every_field_exactly_once():
    form = EmployeeForm()
    names = [bf.name for _, _, fields in form.sections() for bf in fields]
    assert sorted(names) == sorted(form.fields)
    assert len(names) == len(set(names))
```

### hr/tests/test_models.py

| Field | Value |
| --- | --- |
| Bytes | 6176 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: Employee / Department model rules, querysets and history."""

import datetime as dt
import re

import pytest
from django.core.exceptions import ValidationError
from django.db.models import ProtectedError

from hr.models import Employee
from hr.tests.factories import DepartmentFactory, EmployeeFactory, make_saudi_iban


def clean_errors(employee):
    with pytest.raises(ValidationError) as exc:
        employee.clean()
    return exc.value.message_dict


# --- Simple properties (no DB) -----------------------------------------------

def test_full_name():
    emp = EmployeeFactory.build(first_name="Ahmed", last_name="Khan")
    assert emp.full_name == "Ahmed Khan"


def test_str_shows_employee_no_and_name():
    emp = EmployeeFactory.build(employee_no="EMP-00007", first_name="Ahmed", last_name="Khan")
    assert str(emp) == "EMP-00007 - Ahmed Khan"


def test_is_saudi_depends_on_nationality():
    assert EmployeeFactory.build(nationality="SA").is_saudi is True
    assert EmployeeFactory.build(nationality="IN").is_saudi is False


# --- clean() business rules (no DB) ------------------------------------------

def test_saudi_must_have_national_id_starting_with_1():
    emp = EmployeeFactory.build(nationality="SA", id_number="2123456789")
    assert "id_number" in clean_errors(emp)


def test_expat_must_have_iqama_starting_with_2():
    emp = EmployeeFactory.build(nationality="IN", id_number="1123456789")
    assert "id_number" in clean_errors(emp)


def test_saudi_with_national_id_is_valid():
    EmployeeFactory.build(nationality="SA", id_number="1123456789").clean()


def test_birth_date_must_be_before_hire_date():
    emp = EmployeeFactory.build(date_of_birth=dt.date(2021, 1, 1), hire_date=dt.date(2020, 1, 1))
    assert "date_of_birth" in clean_errors(emp)


def test_birth_date_equal_to_hire_date_is_rejected():
    same_day = dt.date(2020, 1, 1)
    emp = EmployeeFactory.build(date_of_birth=same_day, hire_date=same_day)
    assert "date_of_birth" in clean_errors(emp)


def test_termination_cannot_be_before_hire():
    emp = EmployeeFactory.build(
        hire_date=dt.date(2020, 1, 1),
        termination_date=dt.date(2019, 12, 31),
        status=Employee.Status.TERMINATED,
    )
    assert "termination_date" in clean_errors(emp)


def test_terminated_status_requires_termination_date():
    emp = EmployeeFactory.build(status=Employee.Status.TERMINATED, termination_date=None)
    assert "termination_date" in clean_errors(emp)


def test_termination_date_requires_terminated_status():
    emp = EmployeeFactory.build(
        status=Employee.Status.ACTIVE, termination_date=dt.date(2024, 1, 1)
    )
    assert "status" in clean_errors(emp)


def test_valid_terminated_employee_passes_clean():
    EmployeeFactory.build(
        status=Employee.Status.TERMINATED, termination_date=dt.date(2024, 1, 1)
    ).clean()


# --- Persistence (DB) --------------------------------------------------------

@pytest.mark.django_db
def test_employee_no_is_generated_sequentially():
    first = EmployeeFactory()
    second = EmployeeFactory()

    assert re.fullmatch(r"EMP-\d{5}", first.employee_no)
    assert int(second.employee_no[4:]) == int(first.employee_no[4:]) + 1


@pytest.mark.django_db
def test_employee_no_does_not_change_on_resave():
    emp = EmployeeFactory()
    original = emp.employee_no
    emp.job_title = "Supervisor"
    emp.save()
    emp.refresh_from_db()
    assert emp.employee_no == original


@pytest.mark.django_db
def test_save_normalizes_iban():
    iban = make_saudi_iban()
    spaced = " ".join(iban[i:i + 4] for i in range(0, len(iban), 4)).lower()
    emp = EmployeeFactory(iban=spaced)
    emp.refresh_from_db()
    assert emp.iban == iban


@pytest.mark.django_db
def test_department_with_employees_cannot_be_deleted():
    dept = DepartmentFactory()
    EmployeeFactory(department=dept)
    with pytest.raises(ProtectedError):
        dept.delete()


@pytest.mark.django_db
def test_history_is_recorded_on_every_change():
    emp = EmployeeFactory(job_title="Technician")
    emp.job_title = "Supervisor"
    emp.save()

    assert emp.history.count() == 2
    assert emp.history.first().job_title == "Supervisor"


# --- QuerySet methods (DB) ---------------------------------------------------

@pytest.mark.django_db
def test_active_excludes_terminated():
    active = EmployeeFactory()
    EmployeeFactory(status=Employee.Status.TERMINATED, termination_date=dt.date(2024, 1, 1))
    assert list(Employee.objects.active()) == [active]


@pytest.mark.django_db
def test_search_matches_name_employee_no_and_id():
    ahmed = EmployeeFactory(first_name="Ahmed", last_name="Khan", id_number="2000000001")
    sara = EmployeeFactory(first_name="Sara", last_name="Ali", id_number="2000000002")

    assert list(Employee.objects.search("ahm")) == [ahmed]
    assert list(Employee.objects.search("ahmed khan")) == [ahmed]
    assert list(Employee.objects.search(sara.employee_no)) == [sara]
    assert list(Employee.objects.search("2000000002")) == [sara]
    assert set(Employee.objects.search("")) == {ahmed, sara}
    assert list(Employee.objects.search("nobody")) == []


@pytest.mark.django_db
def test_with_expiring_documents():
    today = dt.date(2026, 1, 1)
    far = dt.date(2027, 1, 1)
    iqama_soon = EmployeeFactory(id_expiry=dt.date(2026, 1, 20), passport_expiry=far)
    already_expired = EmployeeFactory(id_expiry=dt.date(2025, 12, 1), passport_expiry=far)
    passport_soon = EmployeeFactory(id_expiry=far, passport_expiry=dt.date(2026, 1, 10))
    EmployeeFactory(id_expiry=far, passport_expiry=far)                     # not expiring
    EmployeeFactory(id_expiry=far, passport_expiry=None)                    # no passport
    EmployeeFactory(                                                        # terminated
        id_expiry=dt.date(2026, 1, 5),
        status=Employee.Status.TERMINATED,
        termination_date=dt.date(2025, 6, 1),
    )

    result = list(Employee.objects.with_expiring_documents(within_days=30, today=today))

    # Sorted by whichever document (iqama or passport) expires first.
    assert result == [already_expired, passport_soon, iqama_soon]
```

### hr/tests/test_validators.py

| Field | Value |
| --- | --- |
| Bytes | 2476 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: Saudi-specific field validators (no database)."""

import pytest
from django.core.exceptions import ValidationError

from hr.tests.factories import make_saudi_iban
from hr.validators import (
    normalize_iban,
    validate_id_number,
    validate_saudi_iban,
    validate_saudi_mobile,
)

VALID_IBAN = "SA0380000000608010167519"


# --- IBAN -------------------------------------------------------------------

def test_known_valid_saudi_iban_passes():
    validate_saudi_iban(VALID_IBAN)


def test_generated_iban_with_alphanumeric_account_passes():
    validate_saudi_iban(make_saudi_iban(bank="10", account="ABC123456789012345"))


def test_iban_with_spaces_and_lowercase_passes():
    validate_saudi_iban("sa03 8000 0000 6080 1016 7519")


def test_normalize_iban_strips_spaces_and_uppercases():
    assert normalize_iban(" sa03 8000 0000 6080 1016 7519 ") == VALID_IBAN


@pytest.mark.parametrize(
    "bad",
    [
        "SA038000000060801016751",     # 23 chars, too short
        "SA03800000006080101675190",   # 25 chars, too long
        "AE0380000000608010167519",    # not a Saudi IBAN
        "SA0480000000608010167519",    # wrong check digits
        "SA0380000000608010167!19",    # illegal character
        "",
    ],
)
def test_invalid_iban_is_rejected(bad):
    with pytest.raises(ValidationError):
        validate_saudi_iban(bad)


# --- Mobile -----------------------------------------------------------------

def test_valid_saudi_mobile_passes():
    validate_saudi_mobile("0512345678")


@pytest.mark.parametrize(
    "bad", ["512345678", "0412345678", "05123456789", "+966512345678", "05-1234567"]
)
def test_invalid_saudi_mobile_is_rejected(bad):
    with pytest.raises(ValidationError):
        validate_saudi_mobile(bad)


# --- National ID / Iqama ------------------------------------------------------

@pytest.mark.parametrize("good", ["1234567890", "2234567890"])
def test_valid_id_number_passes(good):
    validate_id_number(good)


@pytest.mark.parametrize("bad", ["3234567890", "123456789", "12345678901", "12345abcde"])
def test_invalid_id_number_is_rejected(bad):
    with pytest.raises(ValidationError):
        validate_id_number(bad)


def test_build_saudi_iban_produces_valid_ibans():
    from hr.validators import build_saudi_iban

    iban = build_saudi_iban(bank="80", account="000000608010167519")
    assert iban == VALID_IBAN
    validate_saudi_iban(build_saudi_iban(bank="10", account="ABC123456789012345"))
```

### hr/tests/test_views.py

| Field | Value |
| --- | --- |
| Bytes | 9868 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: URL -> permission -> view -> form -> PostgreSQL -> template."""

import datetime as dt

import pytest
from django.contrib.admin.sites import site as admin_site
from django.urls import reverse

from hr.models import Employee
from hr.tests.factories import DepartmentFactory, EmployeeFactory, make_saudi_iban

pytestmark = pytest.mark.django_db

LIST_URL = reverse("hr:employee_list")
CREATE_URL = reverse("hr:employee_create")
EXPIRING_URL = reverse("hr:expiring_documents")


def form_data(**overrides):
    data = {
        "first_name": "Ahmed",
        "last_name": "Khan",
        "name_ar": "أحمد خان",
        "nationality": "IN",
        "id_number": "2123456789",
        "id_expiry": "2027-05-01",
        "passport_no": "P1234567",
        "passport_expiry": "2028-05-01",
        "date_of_birth": "1990-03-15",
        "gender": "M",
        "department": DepartmentFactory().pk,
        "job_title": "AC Technician",
        "hire_date": "2022-02-01",
        "termination_date": "",
        "status": "active",
        "mobile": "0512345678",
        "email": "ahmed@example.com",
        "bank_name": "Al Rajhi Bank",
        "iban": make_saudi_iban(),
    }
    data.update(overrides)
    return data


# --- Access control -----------------------------------------------------------

def test_anonymous_user_is_redirected_to_login(client):
    response = client.get(LIST_URL)
    assert response.status_code == 302
    assert response.url.startswith(reverse("login"))


def test_user_without_permission_gets_403(no_perm_client):
    assert no_perm_client.get(LIST_URL).status_code == 403


def test_viewer_cannot_open_create_form(viewer_client):
    assert viewer_client.get(CREATE_URL).status_code == 403


def test_viewer_cannot_edit(viewer_client):
    emp = EmployeeFactory()
    url = reverse("hr:employee_update", args=[emp.pk])
    assert viewer_client.post(url, form_data()).status_code == 403


def test_login_page_renders(client):
    assert client.get(reverse("login")).status_code == 200


def test_root_shows_dashboard(hr_client):
    response = hr_client.get("/")
    assert response.status_code == 200
    assert "core/dashboard.html" in [t.name for t in response.templates]


# --- UI: empty state & form sections ------------------------------------------

def test_empty_list_invites_to_add_first_employee(hr_client):
    html = hr_client.get(LIST_URL).content.decode()
    assert "Add your first employee" in html
    assert CREATE_URL in html


def test_empty_list_without_add_permission_has_no_add_button(viewer_client):
    html = viewer_client.get(LIST_URL).content.decode()
    assert "Add your first employee" not in html
    assert CREATE_URL not in html


def test_employee_form_is_grouped_into_sections(hr_client):
    response = hr_client.get(CREATE_URL)
    html = response.content.decode()

    for heading in ["Personal", "Identity documents", "Employment", "Contact &amp; bank"]:
        assert heading in html, heading
    for name in response.context["form"].fields:      # every field still rendered
        assert f'name="{name}"' in html, name


def test_list_rows_show_initials_avatar(viewer_client):
    EmployeeFactory(first_name="Ahmed", last_name="Khan")
    html = viewer_client.get(LIST_URL).content.decode()
    assert 'class="avatar"' in html
    assert ">AK<" in html


# --- List + search (HTMX) ------------------------------------------------------

def test_list_shows_employees(viewer_client):
    emp = EmployeeFactory(first_name="Ahmed", last_name="Khan")
    response = viewer_client.get(LIST_URL)

    assert response.status_code == 200
    assert "Ahmed Khan" in response.content.decode()
    assert emp.employee_no in response.content.decode()


def test_search_filters_list(viewer_client):
    EmployeeFactory(first_name="Ahmed", last_name="Khan")
    EmployeeFactory(first_name="Sara", last_name="Ali")

    html = viewer_client.get(LIST_URL, {"q": "sara"}).content.decode()

    assert "Sara Ali" in html
    assert "Ahmed Khan" not in html


def test_htmx_search_returns_only_the_table_partial(viewer_client):
    EmployeeFactory(first_name="Sara", last_name="Ali")

    response = viewer_client.get(LIST_URL, {"q": "sara"}, HTTP_HX_REQUEST="true")
    html = response.content.decode()

    assert response.status_code == 200
    assert "<html" not in html
    assert "Sara Ali" in html
    assert [t.name for t in response.templates][0] == "hr/partials/employee_table.html"


def test_page_uses_local_htmx_not_cdn(viewer_client):
    html = viewer_client.get(LIST_URL).content.decode()
    assert "vendor/htmx-2.0.4.min.js" in html
    assert "unpkg.com" not in html


def test_arabic_request_renders_rtl(viewer_client):
    html = viewer_client.get(LIST_URL, HTTP_ACCEPT_LANGUAGE="ar").content.decode()
    assert 'dir="rtl"' in html


# --- Create ------------------------------------------------------------------

def test_create_valid_employee(hr_client, hr_user):
    response = hr_client.post(CREATE_URL, form_data())

    emp = Employee.objects.get()
    assert response.status_code == 302
    assert response.url == reverse("hr:employee_detail", args=[emp.pk])
    assert emp.employee_no.startswith("EMP-")
    assert emp.history.get().history_user == hr_user


def test_create_rejects_invalid_iban(hr_client):
    response = hr_client.post(CREATE_URL, form_data(iban="SA0000000000000000000000"))

    assert response.status_code == 200
    assert "iban" in response.context["form"].errors
    assert not Employee.objects.exists()


def test_create_rejects_saudi_with_iqama_number(hr_client):
    response = hr_client.post(CREATE_URL, form_data(nationality="SA", id_number="2123456789"))

    assert "id_number" in response.context["form"].errors
    assert not Employee.objects.exists()


def test_create_rejects_duplicate_id_number(hr_client):
    EmployeeFactory(id_number="2123456789")
    response = hr_client.post(CREATE_URL, form_data(id_number="2123456789"))

    assert "id_number" in response.context["form"].errors
    assert Employee.objects.count() == 1


# --- Update + detail -----------------------------------------------------------

def test_edit_form_is_prefilled_with_iso_dates(hr_client):
    emp = EmployeeFactory(hire_date=dt.date(2022, 2, 1), job_title="AC Technician")

    html = hr_client.get(reverse("hr:employee_update", args=[emp.pk])).content.decode()

    # <input type="date"> only shows values in YYYY-MM-DD format.
    assert 'type="date"' in html
    assert 'value="2022-02-01"' in html
    assert 'value="AC Technician"' in html


def test_create_accepts_iban_with_spaces_and_stores_it_compact(hr_client):
    iban = make_saudi_iban()
    spaced = " ".join(iban[i:i + 4] for i in range(0, len(iban), 4))

    hr_client.post(CREATE_URL, form_data(iban=spaced))

    assert Employee.objects.get().iban == iban


def test_update_changes_employee_and_records_history(hr_client):
    emp = EmployeeFactory(job_title="Technician")
    url = reverse("hr:employee_update", args=[emp.pk])

    data = form_data(
        id_number=emp.id_number, iban=emp.iban, job_title="Senior Technician"
    )
    response = hr_client.post(url, data)

    emp.refresh_from_db()
    assert response.status_code == 302
    assert emp.job_title == "Senior Technician"
    assert emp.history.count() == 2


def test_detail_shows_employee_and_change_history(viewer_client):
    emp = EmployeeFactory(first_name="Ahmed", last_name="Khan", job_title="Technician")
    emp.job_title = "Supervisor"
    emp.save()

    response = viewer_client.get(reverse("hr:employee_detail", args=[emp.pk]))
    html = response.content.decode()

    assert response.status_code == 200
    assert "Ahmed Khan" in html
    assert len(response.context["history"]) == 2


def test_detail_404_for_missing_employee(viewer_client):
    assert viewer_client.get(reverse("hr:employee_detail", args=[999999])).status_code == 404


# --- Expiring documents ------------------------------------------------------

def test_expiring_documents_page(viewer_client):
    soon = EmployeeFactory(id_expiry=dt.date.today() + dt.timedelta(days=10))
    later = EmployeeFactory(id_expiry=dt.date.today() + dt.timedelta(days=200))

    html = viewer_client.get(EXPIRING_URL).content.decode()

    assert soon.employee_no in html
    assert later.employee_no not in html


def test_expiring_documents_custom_window(viewer_client):
    later = EmployeeFactory(id_expiry=dt.date.today() + dt.timedelta(days=200))
    html = viewer_client.get(EXPIRING_URL, {"days": "365"}).content.decode()
    assert later.employee_no in html


@pytest.mark.parametrize("bad", ["abc", "-5", "0", "100000"])
def test_expiring_documents_bad_days_param_falls_back_safely(viewer_client, bad):
    response = viewer_client.get(EXPIRING_URL, {"days": bad})
    assert response.status_code == 200
    assert 1 <= response.context["days"] <= 365


# --- Admin -------------------------------------------------------------------

def test_admin_employee_changelist_loads(admin_client):
    EmployeeFactory()
    assert admin_client.get(reverse("admin:hr_employee_changelist")).status_code == 200


def test_admin_cannot_delete_employees(rf, admin_user):
    request = rf.get("/")
    request.user = admin_user
    assert admin_site._registry[Employee].has_delete_permission(request) is False


def test_expiring_page_shows_days_left_and_expired_badges(viewer_client):
    from django.utils import timezone

    today = timezone.localdate()
    EmployeeFactory(id_expiry=today + dt.timedelta(days=10), passport_expiry=None)
    EmployeeFactory(id_expiry=today - dt.timedelta(days=3), passport_expiry=None)

    html = viewer_client.get(EXPIRING_URL).content.decode()

    assert "10 days left" in html
    assert "Expired 3 days ago" in html
    assert "badge-expired" in html
    assert "badge-soon" in html
```

### invoicing/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### invoicing/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 1730 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import datetime as dt
from decimal import Decimal

import factory
from django.utils import timezone

from customers.tests.factories import CustomerFactory
from expenses.tests.factories import UserFactory
from invoicing.models import Invoice, InvoiceLine


class InvoiceFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Invoice

    customer = factory.SubFactory(CustomerFactory)
    issue_date = factory.LazyFunction(timezone.localdate)
    due_date = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=30))
    created_by = factory.SubFactory(UserFactory)


class InvoiceLineFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = InvoiceLine

    invoice = factory.SubFactory(InvoiceFactory)
    description = "AC maintenance"
    quantity = Decimal("1")
    unit_price = Decimal("1000.00")
    vat_rate = Decimal("15")


def invoice_with_lines(*prices, **kwargs):
    inv = InvoiceFactory(**kwargs)
    for price in prices or (Decimal("1000.00"),):
        InvoiceLineFactory(invoice=inv, unit_price=Decimal(price))
    from invoicing.services import recalculate

    recalculate(inv)
    return inv


def issued_invoice(*prices, user=None, issue_date=None, due_date=None, **kwargs):
    """An issued invoice (default: one line of 1000 + 15% VAT = 1150.00)."""
    from invoicing.models import Invoice as _Invoice
    from invoicing.services import issue

    inv = invoice_with_lines(*prices, **kwargs)
    if issue_date or due_date:
        _Invoice.objects.filter(pk=inv.pk).update(
            issue_date=issue_date or inv.issue_date, due_date=due_date or inv.due_date
        )
    issue(inv, user or UserFactory())
    inv.refresh_from_db()
    return inv
```

### invoicing/tests/test_credit_notes.py

| Field | Value |
| --- | --- |
| Bytes | 4891 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: credit notes correct issued invoices without editing them."""

import re
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from expenses.tests.factories import UserFactory
from invoicing.balances import with_balances
from invoicing.models import Invoice
from invoicing.services import create_credit_note, issue, record_payment, recalculate
from invoicing.tests.factories import invoice_with_lines, issued_invoice

pytestmark = pytest.mark.django_db


@pytest.fixture
def user():
    return UserFactory()


def fresh(inv):
    return with_balances(Invoice.objects.filter(pk=inv.pk)).get()


def set_first_line_price(cn, price):
    line = cn.lines.first()
    line.unit_price = D(price)
    line.save()
    recalculate(cn)


def test_draft_credit_note_copies_original(user):
    original = issued_invoice("1000", "200")
    cn = create_credit_note(original, user, reason="Overcharged")

    assert cn.kind == Invoice.Kind.CREDIT_NOTE and cn.is_draft
    assert (cn.original, cn.customer, cn.job) == (original, original.customer, original.job)
    assert cn.reason == "Overcharged"
    assert cn.lines.count() == 2 and cn.total == original.total


def test_credit_note_needs_a_reason(user):
    with pytest.raises(ValidationError):
        create_credit_note(issued_invoice(), user, reason="  ")


def test_only_issued_invoices_can_be_credited(user):
    with pytest.raises(ValidationError):
        create_credit_note(invoice_with_lines(), user, reason="x")


def test_credit_note_cannot_be_credited(user):
    cn = create_credit_note(issued_invoice(), user, reason="x")
    issue(cn, user)
    with pytest.raises(ValidationError):
        create_credit_note(cn, user, reason="x")


def test_issued_credit_note_reduces_balance_and_has_its_own_numbers(user):
    original = issued_invoice()                       # 1150.00
    cn = create_credit_note(original, user, reason="Discount agreed")
    set_first_line_price(cn, "200")                   # 230.00
    issue(cn, user)
    cn.refresh_from_db()

    assert re.fullmatch(r"CN-\d{5}", cn.number)
    assert cn.invoice_type == original.invoice_type
    assert fresh(original).credited == D("230.00")
    assert fresh(original).balance == D("920.00")


def test_draft_credit_note_does_not_reduce_balance(user):
    original = issued_invoice()
    create_credit_note(original, user, reason="x")
    assert fresh(original).balance == D("1150.00")


def test_credit_cannot_exceed_unpaid_balance(user):
    original = issued_invoice()
    record_payment(original, user, amount=D("1035"), date=timezone.localdate(), method="cash", reference="")
    cn = create_credit_note(original, user, reason="x")          # copies 1150.00, balance is 115.00
    with pytest.raises(ValidationError):
        issue(cn, user)
    set_first_line_price(cn, "100")                              # 115.00 incl. VAT = balance
    issue(cn, user)
    assert fresh(original).balance == D("0.00")


def test_fully_paid_invoice_cannot_get_a_credit_note(user):
    original = issued_invoice()
    record_payment(original, user, amount=D("1150"), date=timezone.localdate(), method="cash", reference="")
    with pytest.raises(ValidationError):
        create_credit_note(original, user, reason="x")


def test_credit_note_str_before_and_after_issue(user):
    cn = create_credit_note(issued_invoice(), user, reason="x")
    assert str(cn) == "Draft credit note"
    issue(cn, user)
    cn.refresh_from_db()
    assert str(cn).startswith("CN-")


def test_payments_cannot_be_recorded_on_a_credit_note(user):
    cn = create_credit_note(issued_invoice(), user, reason="x")
    issue(cn, user)
    with pytest.raises(ValidationError):
        record_payment(cn, user, amount=D("1"), date=timezone.localdate(), method="cash", reference="")


def test_job_revenue_is_net_of_credit_notes(user):
    from invoicing.services import create_from_job
    from invoicing.tests.test_from_job import completed_job
    from jobs.costing import job_costing

    job = completed_job(quoted_amount=D("1000"))
    inv = create_from_job(job, user)
    issue(inv, user)
    cn = create_credit_note(inv, user, reason="Partial refund")
    set_first_line_price(cn, "100")
    issue(cn, user)

    assert job_costing(job).revenue == D("900.00")


def test_reason_cleared_while_editing_blocks_issue(user):
    cn = create_credit_note(issued_invoice(), user, reason="Original reason")
    Invoice.objects.filter(pk=cn.pk).update(reason="  ")
    with pytest.raises(ValidationError, match="reason"):
        issue(cn, user)


def test_invoice_with_only_a_credit_note_is_partially_settled(user):
    original = issued_invoice()
    cn = create_credit_note(original, user, reason="Discount")
    set_first_line_price(cn, "100")
    issue(cn, user)
    assert fresh(original).payment_status == "partial"
```

### invoicing/tests/test_from_job.py

| Field | Value |
| --- | --- |
| Bytes | 2916 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: invoice a completed job; job revenue comes from issued invoices."""

from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError

from expenses.tests.factories import UserFactory
from hr.tests.factories import EmployeeFactory
from invoicing.models import Invoice
from invoicing.services import create_from_job, issue
from jobs.costing import job_costing
from jobs.models import Job
from jobs.services import change_status
from jobs.tests.factories import JobFactory

pytestmark = pytest.mark.django_db


@pytest.fixture
def user():
    return UserFactory()


def completed_job(**kwargs):
    job = JobFactory(**kwargs)
    job.technicians.add(EmployeeFactory())
    change_status(job, Job.Status.IN_PROGRESS)
    change_status(job, Job.Status.COMPLETED)
    job.refresh_from_db()
    return job


def test_creates_draft_with_one_line_for_the_quote(user):
    job = completed_job(title="Leaking pipe", service_type="plumbing", quoted_amount=D("650"))

    inv = create_from_job(job, user)

    line = inv.lines.get()
    assert inv.status == Invoice.Status.DRAFT
    assert (inv.customer, inv.job) == (job.customer, job)
    assert line.unit_price == D("650.00") and line.vat_rate == D("15")
    assert job.number in line.description and "Leaking pipe" in line.description
    assert inv.total == D("747.50")
    assert (inv.due_date - inv.issue_date).days == 30


def test_only_completed_jobs_can_be_invoiced(user):
    with pytest.raises(ValidationError):
        create_from_job(JobFactory(quoted_amount=D("100")), user)


def test_job_needs_a_quoted_amount(user):
    with pytest.raises(ValidationError):
        create_from_job(completed_job(quoted_amount=None), user)


def test_job_cannot_be_invoiced_twice(user):
    job = completed_job(quoted_amount=D("100"))
    create_from_job(job, user)
    with pytest.raises(ValidationError):
        create_from_job(job, user)


def test_revenue_uses_quote_until_invoiced_then_invoice(user):
    job = completed_job(quoted_amount=D("1000"))
    assert job_costing(job).revenue == D("1000.00")

    inv = create_from_job(job, user)
    assert job_costing(job).revenue == D("1000.00")         # draft does not count

    line = inv.lines.get()
    line.unit_price = D("1200")                              # final price differs from quote
    line.save()
    from invoicing.services import recalculate

    recalculate(inv)
    issue(inv, user)
    assert job_costing(job).revenue == D("1200.00")          # excl. VAT


def test_draft_invoice_with_a_different_price_does_not_change_revenue(user):
    from invoicing.services import recalculate

    job = completed_job(quoted_amount=D("1000"))
    inv = create_from_job(job, user)
    line = inv.lines.get()
    line.unit_price = D("1500")
    line.save()
    recalculate(inv)
    assert job_costing(job).revenue == D("1000.00")         # still the quote while draft
```

### invoicing/tests/test_models.py

| Field | Value |
| --- | --- |
| Bytes | 6484 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: invoice lines, totals, numbering at issue, locking, snapshots."""

import datetime as dt
import re
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from expenses.tests.factories import UserFactory
from invoicing.models import Invoice, InvoiceLine, InvoiceLocked
from invoicing.services import issue, recalculate
from invoicing.tests.factories import InvoiceFactory, InvoiceLineFactory, invoice_with_lines

pytestmark = pytest.mark.django_db


@pytest.fixture
def user():
    return UserFactory()


# --- lines & totals ----------------------------------------------------------

def test_line_amounts():
    line = InvoiceLineFactory(quantity=D("3"), unit_price=D("99.99"), vat_rate=D("15"))
    assert (line.subtotal, line.vat, line.total) == (D("299.97"), D("45.00"), D("344.97"))


def test_zero_rated_line():
    line = InvoiceLineFactory(unit_price=D("500"), vat_rate=D("0"))
    assert (line.vat, line.total) == (D("0.00"), D("500.00"))


@pytest.mark.parametrize("field, bad", [("quantity", D("0")), ("unit_price", D("-1"))])
def test_line_validation(field, bad):
    line = InvoiceLineFactory()
    setattr(line, field, bad)
    with pytest.raises(ValidationError):
        line.full_clean()


def test_invoice_totals_are_sum_of_lines():
    inv = invoice_with_lines("1000", "250.50")
    assert (inv.subtotal, inv.vat_amount, inv.total) == (D("1250.50"), D("187.58"), D("1438.08"))


def test_due_date_cannot_be_before_issue_date():
    inv = InvoiceFactory()
    inv.due_date = inv.issue_date - dt.timedelta(days=1)
    with pytest.raises(ValidationError) as exc:
        inv.full_clean()
    assert "due_date" in exc.value.message_dict


# --- numbering ---------------------------------------------------------------

def test_draft_has_no_number():
    assert invoice_with_lines().number == ""


def test_numbers_are_assigned_at_issue_in_sequence(user):
    a, b = invoice_with_lines(), invoice_with_lines()
    draft_only = invoice_with_lines()                      # never issued: must not consume a number
    issue(b, user)
    issue(a, user)
    b.refresh_from_db(); a.refresh_from_db(); draft_only.refresh_from_db()

    assert re.fullmatch(r"INV-\d{5}", b.number)
    assert int(a.number[4:]) == int(b.number[4:]) + 1      # issue order, not creation order
    assert draft_only.number == ""


# --- locking -----------------------------------------------------------------

@pytest.fixture
def issued(user):
    inv = invoice_with_lines()
    issue(inv, user)
    inv.refresh_from_db()
    return inv


def test_issued_invoice_cannot_be_saved(issued):
    issued.notes = "changed"
    with pytest.raises(InvoiceLocked):
        issued.save()


def test_issued_invoice_cannot_be_deleted(issued):
    with pytest.raises(InvoiceLocked):
        issued.delete()


def test_issued_invoice_lines_are_locked(issued):
    line = issued.lines.first()
    line.unit_price = D("1")
    with pytest.raises(InvoiceLocked):
        line.save()
    with pytest.raises(InvoiceLocked):
        line.delete()
    with pytest.raises(InvoiceLocked):
        InvoiceLineFactory(invoice=issued)


def test_draft_can_be_deleted_with_lines():
    inv = invoice_with_lines()
    inv.delete()
    assert not InvoiceLine.objects.exists()


# --- issue rules & snapshots ---------------------------------------------------

def test_issue_requires_lines(user):
    with pytest.raises(ValidationError, match="at least one line"):
        issue(InvoiceFactory(), user)


def test_issue_recalculates_totals_from_current_lines(user):
    inv = invoice_with_lines("1000")
    line = inv.lines.get()
    line.unit_price = D("2000")          # edited after the last recalculation
    line.save()
    issue(inv, user)
    inv.refresh_from_db()
    assert inv.total == D("2300.00")


def test_issue_requires_positive_total(user):
    inv = InvoiceFactory()
    InvoiceLineFactory(invoice=inv, unit_price=D("0"))
    recalculate(inv)
    with pytest.raises(ValidationError):
        issue(inv, user)


def test_cannot_issue_twice(issued, user):
    with pytest.raises(ValidationError):
        issue(issued, user)


def test_cannot_issue_with_future_date(user):
    inv = invoice_with_lines()
    Invoice.objects.filter(pk=inv.pk).update(
        issue_date=timezone.localdate() + dt.timedelta(days=1),
        due_date=timezone.localdate() + dt.timedelta(days=31),
    )
    with pytest.raises(ValidationError):
        issue(inv, user)


def test_b2b_customer_gets_standard_tax_invoice(user):
    inv = invoice_with_lines(customer=BusinessCustomerFactory())
    issue(inv, user)
    inv.refresh_from_db()
    assert inv.invoice_type == Invoice.Type.STANDARD


def test_individual_gets_simplified_invoice(user):
    inv = invoice_with_lines(customer=CustomerFactory())
    issue(inv, user)
    inv.refresh_from_db()
    assert inv.invoice_type == Invoice.Type.SIMPLIFIED


def test_b2b_customer_with_incomplete_address_cannot_be_invoiced(user):
    customer = BusinessCustomerFactory()
    customer.__class__.objects.filter(pk=customer.pk).update(postal_code="")
    with pytest.raises(ValidationError):
        issue(invoice_with_lines(customer=customer), user)


def test_buyer_details_are_frozen_at_issue(user):
    customer = BusinessCustomerFactory(name="Old Name LLC")
    inv = invoice_with_lines(customer=customer)
    issue(inv, user)
    customer.name = "New Name LLC"
    customer.save()
    inv.refresh_from_db()

    assert inv.buyer_name == "Old Name LLC"
    assert inv.buyer_vat_number == customer.vat_number
    assert inv.buyer_address == customer.address_line
    assert inv.issued_by == user and inv.issued_at is not None


def test_str_and_search(user):
    inv = invoice_with_lines(customer=CustomerFactory(name="Zahra"))
    assert str(inv) == "Draft invoice"
    issue(inv, user)
    inv.refresh_from_db()
    assert str(inv) == inv.number
    assert list(Invoice.objects.search("zahr")) == [inv]
    assert list(Invoice.objects.search(inv.number)) == [inv]


def test_changes_are_audited(user):
    inv = invoice_with_lines()
    issue(inv, user)
    assert inv.history.count() >= 2


def test_draft_line_can_be_deleted_and_str():
    inv = invoice_with_lines("100", "200")
    line = inv.lines.first()
    assert str(line) == "AC maintenance"
    line.delete()
    assert inv.lines.count() == 1
```

### invoicing/tests/test_payments.py

| Field | Value |
| --- | --- |
| Bytes | 4131 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: recording payments, balances and payment status."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from expenses.tests.factories import UserFactory
from invoicing.balances import with_balances
from invoicing.models import Invoice, Payment
from invoicing.services import delete_payment, record_payment
from invoicing.tests.factories import invoice_with_lines, issued_invoice

pytestmark = pytest.mark.django_db


@pytest.fixture
def user():
    return UserFactory()


@pytest.fixture
def today():
    return timezone.localdate()


def pay(inv, amount, user, date=None, **kw):
    return record_payment(inv, user, amount=D(amount), date=date or timezone.localdate(),
                          method=kw.pop("method", "bank"), reference=kw.pop("reference", "TRX-1"), **kw)


def fresh(inv):
    return with_balances(Invoice.objects.filter(pk=inv.pk)).get()


def test_new_issued_invoice_is_unpaid(today):
    inv = fresh(issued_invoice())
    assert (inv.paid, inv.balance) == (D("0.00"), D("1150.00"))
    assert inv.payment_status == "unpaid"


def test_partial_payment(user):
    inv = issued_invoice()
    pay(inv, "500", user)
    inv = fresh(inv)
    assert (inv.paid, inv.balance) == (D("500.00"), D("650.00"))
    assert inv.payment_status == "partial"


def test_paid_in_instalments(user):
    inv = issued_invoice()
    pay(inv, "500", user)
    pay(inv, "650", user)
    inv = fresh(inv)
    assert inv.balance == D("0.00")
    assert inv.payment_status == "paid"


def test_cannot_overpay(user):
    inv = issued_invoice()
    pay(inv, "1000", user)
    with pytest.raises(ValidationError) as exc:
        pay(inv, "150.01", user)
    assert "amount" in exc.value.message_dict


@pytest.mark.parametrize("amount", ["0", "-5"])
def test_amount_must_be_positive(user, amount):
    with pytest.raises(ValidationError):
        pay(issued_invoice(), amount, user)


def test_cannot_pay_a_draft(user):
    with pytest.raises(ValidationError):
        pay(invoice_with_lines(), "100", user)


def test_payment_date_not_before_invoice_or_in_future(user, today):
    inv = issued_invoice(issue_date=today - dt.timedelta(days=5))
    with pytest.raises(ValidationError):
        pay(inv, "100", user, date=today - dt.timedelta(days=6))
    with pytest.raises(ValidationError):
        pay(inv, "100", user, date=today + dt.timedelta(days=1))
    pay(inv, "100", user, date=today - dt.timedelta(days=5))       # same day is fine


def test_overdue_when_past_due_and_not_fully_paid(user, today):
    inv = issued_invoice(issue_date=today - dt.timedelta(days=40), due_date=today - dt.timedelta(days=10))
    assert fresh(inv).is_overdue is True
    pay(inv, "1150", user)
    assert fresh(inv).is_overdue is False


def test_not_overdue_on_the_due_date(today):
    inv = issued_invoice(issue_date=today - dt.timedelta(days=30), due_date=today)
    assert fresh(inv).is_overdue is False


def test_payment_records_who_received_it(user):
    p = pay(issued_invoice(), "100", user, reference="CHQ-9", note="Cheque")
    assert (p.received_by, p.reference, p.method) == (user, "CHQ-9", "bank")


def test_delete_payment_restores_balance(user):
    inv = issued_invoice()
    p = pay(inv, "500", user)
    payment_id = p.pk
    delete_payment(p)
    assert fresh(inv).balance == D("1150.00")
    assert Payment.history.filter(id=payment_id).count() == 2      # creation + deletion audited


def test_payment_str(user):
    inv = issued_invoice()
    p = pay(inv, "100", user)
    assert str(p) == f"{inv.number}: 100.00"


def test_payment_status_works_without_balance_annotations(user):
    inv = issued_invoice()                       # plain instance, no with_balances()
    assert inv.payment_status == "unpaid"
    assert inv.is_overdue is False


def test_no_payment_status_for_drafts_and_credit_notes(user):
    from invoicing.services import create_credit_note

    assert invoice_with_lines().payment_status is None
    assert create_credit_note(issued_invoice(), user, reason="x").payment_status is None
```

### invoicing/tests/test_receivables.py

| Field | Value |
| --- | --- |
| Bytes | 5741 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: customer balance, statement with running balance, aging buckets."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.utils import timezone

from customers.tests.factories import CustomerFactory
from expenses.tests.factories import UserFactory
from invoicing.balances import aging, customer_balance, statement
from invoicing.services import create_credit_note, issue, recalculate, record_payment
from invoicing.tests.factories import invoice_with_lines, issued_invoice

pytestmark = pytest.mark.django_db

TODAY = dt.date(2026, 6, 30)


@pytest.fixture
def user():
    return UserFactory()


@pytest.fixture
def customer():
    return CustomerFactory()


def inv_on(customer, day, price="1000", due_days=30):
    return issued_invoice(price, customer=customer, issue_date=day, due_date=day + dt.timedelta(days=due_days))


def test_customer_balance(customer, user):
    a = inv_on(customer, timezone.localdate())                     # 1150
    inv_on(customer, timezone.localdate(), price="100")            # 115
    invoice_with_lines("5000", customer=customer)                  # draft: ignored
    issued_invoice(customer=CustomerFactory())                     # other customer: ignored
    record_payment(a, user, amount=D("150"), date=timezone.localdate(), method="cash", reference="")
    assert customer_balance(customer) == D("1115.00")


def test_statement_running_balance(customer, user):
    d = dt.date
    jan = inv_on(customer, d(2026, 1, 10))                         # 1150 (before the period)
    record_payment(jan, user, amount=D("150"), date=d(2026, 1, 20), method="cash", reference="")
    feb = inv_on(customer, d(2026, 2, 5), price="200")             # 230
    record_payment(jan, user, amount=D("1000"), date=d(2026, 2, 10), method="bank", reference="T1")
    cn = create_credit_note(feb, user, reason="Discount")
    line = cn.lines.first(); line.unit_price = D("20"); line.save(); recalculate(cn)
    from invoicing.models import Invoice
    Invoice.objects.filter(pk=cn.pk).update(issue_date=d(2026, 2, 12), due_date=d(2026, 2, 12))
    issue(cn, user)                                                # 23.00 credit

    s = statement(customer, d(2026, 2, 1), d(2026, 2, 28))

    assert s.opening_balance == D("1000.00")                       # 1150 - 150
    assert [(e.kind, e.debit, e.credit, e.balance) for e in s.entries] == [
        ("invoice", D("230.00"), None, D("1230.00")),
        ("payment", None, D("1000.00"), D("230.00")),
        ("credit_note", None, D("23.00"), D("207.00")),
    ]
    assert s.closing_balance == D("207.00")
    assert s.total_debits == D("230.00") and s.total_credits == D("1023.00")


def test_statement_with_no_activity(customer):
    s = statement(customer, dt.date(2026, 1, 1), dt.date(2026, 1, 31))
    assert (s.opening_balance, s.entries, s.closing_balance) == (D("0.00"), [], D("0.00"))


def test_aging_buckets(customer, user):
    d = TODAY
    inv_on(customer, d - dt.timedelta(days=10))                    # due in 20 days -> current
    inv_on(customer, d - dt.timedelta(days=45))                    # 15 days late   -> 1-30
    inv_on(customer, d - dt.timedelta(days=80))                    # 50 days late   -> 31-60
    inv_on(customer, d - dt.timedelta(days=110))                   # 80 days late   -> 61-90
    old = inv_on(customer, d - dt.timedelta(days=200))             # 170 days late  -> 90+
    record_payment(old, user, amount=D("1000"), date=d - dt.timedelta(days=100), method="cash", reference="")
    paid = inv_on(customer, d - dt.timedelta(days=300))            # fully paid -> not listed
    record_payment(paid, user, amount=D("1150"), date=d - dt.timedelta(days=250), method="cash", reference="")

    report = aging(as_of=d)
    row = report.rows[0]

    assert len(report.rows) == 1 and row.customer == customer
    assert row.buckets == {
        "current": D("1150.00"), "1_30": D("1150.00"), "31_60": D("1150.00"),
        "61_90": D("1150.00"), "90_plus": D("150.00"),
    }
    assert row.total == D("4750.00") and row.overdue == D("3600.00")
    assert report.totals["total"] == D("4750.00")
    assert report.totals["overdue"] == D("3600.00")


@pytest.mark.parametrize("days_late, bucket", [(0, "current"), (1, "1_30"), (30, "1_30"), (31, "31_60"),
                                               (60, "31_60"), (61, "61_90"), (90, "61_90"), (91, "90_plus")])
def test_aging_bucket_boundaries(customer, days_late, bucket):
    due = TODAY - dt.timedelta(days=days_late)
    inv_on(customer, due - dt.timedelta(days=30))
    row = aging(as_of=TODAY).rows[0]
    assert row.buckets[bucket] == D("1150.00")


def test_aging_sorted_by_largest_overdue_first(user):
    small, big = CustomerFactory(name="Alpha Small"), CustomerFactory(name="Zulu Big")
    inv_on(small, TODAY - dt.timedelta(days=60), price="100")
    inv_on(big, TODAY - dt.timedelta(days=60), price="5000")
    # biggest overdue first, even though "Alpha" sorts before "Zulu"
    assert [r.customer.name for r in aging(as_of=TODAY).rows] == ["Zulu Big", "Alpha Small"]


def test_statement_opening_balance_subtracts_earlier_credit_notes(customer, user):
    from invoicing.models import Invoice

    d = dt.date
    jan = inv_on(customer, d(2026, 1, 10))                         # 1150
    cn = create_credit_note(jan, user, reason="Discount")
    line = cn.lines.first(); line.unit_price = D("100"); line.save(); recalculate(cn)
    Invoice.objects.filter(pk=cn.pk).update(issue_date=d(2026, 1, 15), due_date=d(2026, 1, 15))
    issue(cn, user)                                                # 115 credit in January

    s = statement(customer, d(2026, 2, 1), d(2026, 2, 28))

    assert s.opening_balance == D("1035.00")
```

### invoicing/tests/test_vat_return.py

| Field | Value |
| --- | --- |
| Bytes | 6848 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: VAT return (ZATCA boxes) built from invoices, credit notes and expenses."""

import datetime as dt
from decimal import Decimal as D

import pytest

from expenses.models import Expense
from expenses.tests.factories import ExpenseFactory, UserFactory
from invoicing.models import Invoice, InvoiceLine
from invoicing.services import create_credit_note, issue, recalculate
from invoicing.tests.factories import InvoiceFactory, invoice_with_lines, issued_invoice
from invoicing.vat_return import parse_period, vat_return

pytestmark = pytest.mark.django_db

Q4 = (dt.date(2025, 10, 1), dt.date(2025, 12, 31))
IN_Q4 = dt.date(2025, 11, 15)
BEFORE_Q4 = dt.date(2025, 9, 30)
AFTER_Q4 = dt.date(2026, 1, 1)


@pytest.fixture
def user():
    return UserFactory()


# --- periods ---------------------------------------------------------------------

@pytest.mark.parametrize(
    "raw, expected",
    [
        ("2025-Q4", (dt.date(2025, 10, 1), dt.date(2025, 12, 31), "2025-Q4")),
        ("2026-Q1", (dt.date(2026, 1, 1), dt.date(2026, 3, 31), "2026-Q1")),
        ("2028-02", (dt.date(2028, 2, 1), dt.date(2028, 2, 29), "2028-02")),
        ("2025-11", (dt.date(2025, 11, 1), dt.date(2025, 11, 30), "2025-11")),
    ],
)
def test_parse_period(raw, expected):
    assert parse_period(raw, today=dt.date(2026, 5, 5)) == expected


@pytest.mark.parametrize("raw", ["", "2025-Q5", "2025-13", "nonsense", None])
def test_invalid_period_defaults_to_current_quarter(raw):
    assert parse_period(raw, today=dt.date(2026, 5, 5)) == (dt.date(2026, 4, 1), dt.date(2026, 6, 30), "2026-Q2")


# --- sales -------------------------------------------------------------------------

def sale(user, day, *lines):
    """Issued invoice dated `day` with (price, vat_rate) lines."""
    inv = InvoiceFactory(issue_date=day, due_date=day + dt.timedelta(days=30))
    for price, rate in lines:
        InvoiceLine.objects.create(invoice=inv, description="Work", unit_price=D(price), vat_rate=D(rate))
    recalculate(inv)
    issue(inv, user)
    inv.refresh_from_db()
    return inv


def test_standard_and_zero_rated_sales(user):
    sale(user, IN_Q4, ("1000", "15"), ("200", "0"))
    sale(user, IN_Q4, ("500", "15"))

    r = vat_return(*Q4)

    assert (r.sales_standard.amount, r.sales_standard.adjustment, r.sales_standard.vat) == (
        D("1500.00"), D("0.00"), D("225.00"),
    )
    assert (r.sales_zero.amount, r.sales_zero.vat) == (D("200.00"), D("0.00"))
    assert r.total_sales.amount == D("1700.00") and r.total_sales.vat == D("225.00")


def test_only_issued_invoices_inside_the_period_count(user):
    sale(user, BEFORE_Q4, ("1000", "15"))
    invoice_with_lines("9999", issue_date=IN_Q4, due_date=IN_Q4)        # draft
    r = vat_return(*Q4)
    assert r.sales_standard.amount == D("0.00")
    assert r.warnings["draft_invoices"] == 1


def test_credit_notes_are_adjustments_in_the_period_they_are_issued(user):
    old = sale(user, BEFORE_Q4, ("1000", "15"))                         # Q3 invoice
    cn = create_credit_note(old, user, reason="Discount")
    line = cn.lines.get(); line.unit_price = D("100"); line.save(); recalculate(cn)
    Invoice.objects.filter(pk=cn.pk).update(issue_date=IN_Q4, due_date=IN_Q4)
    issue(cn, user)                                                     # issued in Q4

    r = vat_return(*Q4)

    assert r.sales_standard.amount == D("0.00")
    assert r.sales_standard.adjustment == D("-100.00")
    assert r.sales_standard.vat == D("-15.00")


# --- purchases ---------------------------------------------------------------------

def expense(day, total, rate, status):
    e = ExpenseFactory(date=day, total=D(total), vat_rate=D(rate),
                       vendor_vat_number="300000000000003" if rate else "")
    Expense.objects.filter(pk=e.pk).update(status=status)
    return e


def test_purchases_use_approved_expenses_only(user):
    expense(IN_Q4, "115", "15", Expense.Status.APPROVED)               # 100 + 15
    expense(IN_Q4, "230", "15", Expense.Status.APPROVED)               # 200 + 30
    expense(IN_Q4, "50", "0", Expense.Status.APPROVED)                 # no VAT
    expense(IN_Q4, "1150", "15", Expense.Status.SUBMITTED)             # not yet approved
    expense(AFTER_Q4, "115", "15", Expense.Status.APPROVED)            # next period

    r = vat_return(*Q4)

    assert (r.purchases_standard.amount, r.purchases_standard.vat) == (D("300.00"), D("45.00"))
    assert (r.purchases_zero.amount, r.purchases_zero.vat) == (D("50.00"), D("0.00"))
    assert r.total_purchases.amount == D("350.00")
    assert r.warnings["unapproved_expenses"] == 1


# --- net ---------------------------------------------------------------------------

def test_net_vat_due(user):
    sale(user, IN_Q4, ("1000", "15"))                                   # output 150
    expense(IN_Q4, "115", "15", Expense.Status.APPROVED)               # input 15
    r = vat_return(*Q4)
    assert (r.output_vat, r.input_vat, r.net_vat) == (D("150.00"), D("15.00"), D("135.00"))
    assert r.is_refund is False


def test_net_vat_refundable(user):
    expense(IN_Q4, "1150", "15", Expense.Status.APPROVED)              # input 150
    r = vat_return(*Q4)
    assert r.net_vat == D("-150.00")
    assert r.is_refund is True


def test_empty_period():
    r = vat_return(*Q4)
    assert (r.output_vat, r.input_vat, r.net_vat) == (D("0.00"), D("0.00"), D("0.00"))
    assert r.documents == []
    assert r.is_refund is False            # nothing to pay is not a refund


# --- drill-down & CSV ----------------------------------------------------------------

def test_documents_list_every_counted_item(user):
    inv = sale(user, IN_Q4, ("1000", "15"))
    e = expense(IN_Q4, "115", "15", Expense.Status.APPROVED)
    r = vat_return(*Q4)
    refs = {(d.kind, d.reference) for d in r.documents}
    assert refs == {("invoice", inv.number), ("expense", e.number)}
    doc = next(d for d in r.documents if d.kind == "invoice")
    assert (doc.amount, doc.vat) == (D("1000.00"), D("150.00"))


def test_csv_rows(user):
    from invoicing.vat_return import csv_rows

    sale(user, IN_Q4, ("1000", "15"))
    rows = list(csv_rows(vat_return(*Q4)))
    assert rows[0] == ["Type", "Date", "Reference", "Party", "VAT rate", "Amount excl. VAT", "VAT"]
    assert rows[1][0] == "invoice" and rows[1][5:] == ["1000.00", "150.00"]


def test_credit_notes_are_negative_in_the_document_list(user):
    old = sale(user, BEFORE_Q4, ("1000", "15"))
    cn = create_credit_note(old, user, reason="Discount")
    line = cn.lines.get(); line.unit_price = D("100"); line.save(); recalculate(cn)
    Invoice.objects.filter(pk=cn.pk).update(issue_date=IN_Q4, due_date=IN_Q4)
    issue(cn, user)

    doc = vat_return(*Q4).documents[0]

    assert doc.kind == "credit_note"
    assert (doc.amount, doc.vat) == (D("-100.00"), D("-15.00"))
```

### invoicing/tests/test_vat_views.py

| Field | Value |
| --- | --- |
| Bytes | 2361 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Integration tests: VAT return page, CSV download, dashboard and sidebar."""

from decimal import Decimal as D

import pytest
from django.urls import reverse

from invoicing.tests.factories import issued_invoice

pytestmark = pytest.mark.django_db

VAT_URL = reverse("invoicing:vat_return")


@pytest.fixture
def finance(client_with_perms):
    return client_with_perms("view_vat_return", "view_invoice", "view_expense")


def test_requires_permission(client_with_perms):
    client = client_with_perms("view_invoice", "view_expense")
    assert client.get(VAT_URL).status_code == 403


def test_page_shows_boxes_for_selected_period(finance):
    inv = issued_invoice()                                    # issued today, 1000 + 150
    from django.utils import timezone

    t = timezone.localdate()
    period = f"{t.year}-Q{(t.month - 1) // 3 + 1}"
    response = finance.get(VAT_URL, {"period": period})
    html = response.content.decode()

    assert response.status_code == 200
    assert response.context["report"].output_vat == D("150.00")
    assert response.context["period"] == period
    assert "150.00" in html and inv.number in html


def test_default_period_is_current_quarter(finance):
    from django.utils import timezone

    t = timezone.localdate()
    assert finance.get(VAT_URL).context["period"] == f"{t.year}-Q{(t.month - 1) // 3 + 1}"


def test_csv_download(finance):
    issued_invoice()
    response = finance.get(VAT_URL, {"format": "csv"})
    body = response.content.decode("utf-8-sig")
    assert response["Content-Type"].startswith("text/csv")
    assert "attachment" in response["Content-Disposition"] and ".csv" in response["Content-Disposition"]
    assert body.splitlines()[0].startswith("Type,Date,Reference")
    assert "1000.00" in body


def test_sidebar_link_with_permission(finance):
    assert VAT_URL in finance.get(reverse("home")).content.decode()


def test_sidebar_hides_link_without_permission(viewer_client):
    assert VAT_URL not in viewer_client.get(reverse("home")).content.decode()


def test_dashboard_vat_this_quarter(finance):
    issued_invoice()
    ctx = finance.get(reverse("home")).context
    assert ctx["vat_due_this_quarter"] == D("150.00")


def test_dashboard_hides_vat_without_permission(viewer_client):
    assert "vat_due_this_quarter" not in viewer_client.get(reverse("home")).context
```

### invoicing/tests/test_zatca.py

| Field | Value |
| --- | --- |
| Bytes | 1981 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
"""Unit tests: ZATCA Phase 1 QR payload (TLV, base64) and QR rendering.

Spec (ZATCA e-invoicing, simplified invoices): five TLV fields
  1 seller name, 2 seller VAT number, 3 timestamp, 4 invoice total (incl. VAT),
  5 VAT total. Tag = 1 byte, length = 1 byte (UTF-8 byte length), value = UTF-8.
"""

import base64
import datetime as dt
from decimal import Decimal as D

import pytest

from invoicing.zatca import qr_payload, qr_svg, tlv


def test_tlv_single_field():
    assert tlv(1, "ABC") == bytes([1, 3]) + b"ABC"


def test_tlv_length_counts_utf8_bytes_not_characters():
    arabic = "شركة"                       # 4 characters, 8 bytes in UTF-8
    assert tlv(1, arabic)[:2] == bytes([1, 8])
    assert tlv(1, arabic)[2:].decode("utf-8") == arabic


def test_tlv_rejects_values_longer_than_255_bytes():
    with pytest.raises(ValueError, match="255 bytes"):
        tlv(1, "x" * 256)


def test_payload_matches_spec_layout():
    payload = qr_payload(
        seller_name="Bobs Records",
        vat_number="310122393500003",
        timestamp=dt.datetime(2022, 4, 25, 15, 30, tzinfo=dt.UTC),
        total=D("1000"),
        vat_total=D("150"),
    )
    expected = (
        bytes([1, 12]) + b"Bobs Records"
        + bytes([2, 15]) + b"310122393500003"
        + bytes([3, 20]) + b"2022-04-25T15:30:00Z"
        + bytes([4, 7]) + b"1000.00"
        + bytes([5, 6]) + b"150.00"
    )
    assert base64.b64decode(payload) == expected


def test_timestamp_is_converted_to_utc():
    riyadh = dt.timezone(dt.timedelta(hours=3))
    payload = qr_payload(
        seller_name="A", vat_number="310122393500003",
        timestamp=dt.datetime(2026, 1, 1, 3, 0, tzinfo=riyadh),   # = 00:00 UTC
        total=D("1"), vat_total=D("0"),
    )
    assert b"2026-01-01T00:00:00Z" in base64.b64decode(payload)


def test_qr_svg_is_inline_svg():
    svg = qr_svg("AQxCb2Jz")
    assert svg.lstrip().startswith("<svg") or svg.lstrip().startswith("<?xml")
    assert "</svg>" in svg
```

### jobs/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### jobs/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 406 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import factory

from customers.tests.factories import CustomerFactory
from expenses.tests.factories import UserFactory
from jobs.models import Job


class JobFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Job

    customer = factory.SubFactory(CustomerFactory)
    service_type = Job.ServiceType.AC
    title = "AC not cooling"
    created_by = factory.SubFactory(UserFactory)
```

### leave/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### leave/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 883 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import datetime as dt

from expenses.tests.factories import UserFactory
from hr.tests.factories import EmployeeFactory
from leave.models import LeaveRequest, LeaveType


def leave_type(code: str) -> LeaveType:
    return LeaveType.objects.get(code=code)


def make_request(employee=None, code="ANNUAL", start=dt.date(2026, 3, 1), end=dt.date(2026, 3, 5),
                 status=LeaveRequest.Status.PENDING, **kwargs) -> LeaveRequest:
    """Create a request directly (bypassing validation) for test setup."""
    from leave.services import count_days

    lt = leave_type(code)
    return LeaveRequest.objects.create(
        employee=employee or EmployeeFactory(hire_date=dt.date(2015, 1, 1)),
        leave_type=lt, start_date=start, end_date=end, days=count_days(lt, start, end),
        status=status, created_by=kwargs.pop("created_by", None) or UserFactory(), **kwargs,
    )
```

### loans/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### loans/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 672 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import datetime as dt
from decimal import Decimal

from expenses.tests.factories import UserFactory
from hr.tests.factories import EmployeeFactory
from loans.models import Loan


def make_loan(employee=None, amount="3000", installment="500", first_month=dt.date(2026, 1, 1),
              status=Loan.Status.APPROVED, kind=Loan.Kind.LOAN, **kwargs) -> Loan:
    return Loan.objects.create(
        employee=employee or EmployeeFactory(hire_date=dt.date(2015, 1, 1)),
        kind=kind, amount=Decimal(amount), installment=Decimal(installment), first_month=first_month,
        status=status, requested_by=kwargs.pop("requested_by", None) or UserFactory(), **kwargs,
    )
```

### payroll/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### payroll/tests/factories.py

| Field | Value |
| --- | --- |
| Bytes | 690 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py
import datetime as dt
from decimal import Decimal

import factory

from hr.tests.factories import EmployeeFactory
from payroll.models import PayrollRun, SalaryStructure


class PayrollRunFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = PayrollRun
        django_get_or_create = ("year", "month")

    year = 2026
    month = 1


class SalaryStructureFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = SalaryStructure

    employee = factory.SubFactory(EmployeeFactory)
    effective_from = dt.date(2020, 1, 1)
    basic = Decimal("4800.00")
    housing = Decimal("1200.00")
    transport = Decimal("600.00")
    other = Decimal("600.00")
```

### security/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### tools/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### zatca/tests/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 18 |
| Why | test |
| Status | Full content |


```py

```

### backups/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### backups/apps.py

| Field | Value |
| --- | --- |
| Bytes | 176 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py
from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class BackupsConfig(AppConfig):
    name = "backups"
    verbose_name = _("Backups")
```

### backups/management/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### backups/management/commands/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### config/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### config/asgi.py

| Field | Value |
| --- | --- |
| Bytes | 389 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py
"""
ASGI config for config project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_asgi_application()
```

### contracts/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### contracts/migrations/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### contracts/templatetags/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### core/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### core/admin.py

| Field | Value |
| --- | --- |
| Bytes | 63 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py
from django.contrib import admin

# Register your models here.
```

### core/management/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### core/management/commands/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### core/migrations/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### core/templatetags/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### customers/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```

### customers/migrations/__init__.py

| Field | Value |
| --- | --- |
| Bytes | 0 |
| Score | 0 |
| Why | context |
| Status | Full content |


```py

```