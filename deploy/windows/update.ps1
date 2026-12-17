#Requires -RunAsAdministrator
# Afaq ERP - install a new version from GitHub.
#
#     powershell -ExecutionPolicy Bypass -File deploy\windows\update.ps1
#
# 1. Backs up the database and uploaded files to BACKUP_DIR first
#    (e.g. E:/Afaq ERP Backups = the backup disk on the host's D: drive).
#    If the backup fails, the update stops and nothing is changed.
# 2. Gets the new code (git pull) and installs new packages.
# 3. Creates or refreshes the hourly "AfaqERP ZATCA" task (sends invoices that are
#    waiting; does nothing while the ZATCA unit is paused).
# 4. Restarts the server and shows the ZATCA unit state (paused / IN USE).
# Tables and static files are updated by start.ps1 when the server starts again.
# Existing data is kept: migrations only add or change what the new version needs.

$ErrorActionPreference = "Stop"
$App = (Resolve-Path "$PSScriptRoot\..\..").Path
Set-Location $App
$Py = "$App\venv\Scripts\python.exe"
$Utf8 = New-Object System.Text.UTF8Encoding $false

function Invoke-Native {
    param([string]$Program, [string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Program $($Arguments -join ' ') failed (exit $LASTEXITCODE)" }
}

function Read-DotEnv {
    $values = @{}
    foreach ($line in [IO.File]::ReadAllLines("$App\.env", $Utf8)) {
        if ($line -match "^\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)$") {
            $values[$Matches[1]] = $Matches[2].Trim().Trim("'").Trim('"')
        }
    }
    return $values
}

function Get-Setting($values, $name, $default) {
    if ($values.ContainsKey($name) -and $values[$name]) { return $values[$name] }
    return $default
}

Write-Host "== 1/4 Backup before the update" -ForegroundColor Cyan
$settings = Read-DotEnv
$backupDir = Get-Setting $settings "BACKUP_DIR" "$App\backups_data"
New-Item -ItemType Directory -Force $backupDir | Out-Null
# The nightly "AfaqERP Backup" task runs as NETWORK SERVICE (S-1-5-20) and must write here too.
Invoke-Native "icacls" @($backupDir, "/grant", "*S-1-5-20:(OI)(CI)M", "/Q")
Invoke-Native $Py @("manage.py", "backup")
Write-Host "Backup saved in $backupDir" -ForegroundColor Green

Write-Host "== 2/4 New version" -ForegroundColor Cyan
Invoke-Native "git" @("pull", "--ff-only")
Invoke-Native $Py @("-m", "pip", "install", "-r", "requirements.txt")

Write-Host "== 3/4 ZATCA task" -ForegroundColor Cyan
$service = New-ScheduledTaskPrincipal -UserId "NT AUTHORITY\NETWORK SERVICE" -LogonType ServiceAccount
$zatcaLimit = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 30) -StartWhenAvailable `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$zatca = New-ScheduledTaskAction -Execute $Py -WorkingDirectory $App -Argument "manage.py zatca_send_pending"
$hourly = New-ScheduledTaskTrigger -Once -At 12:05am -RepetitionInterval (New-TimeSpan -Hours 1)
Register-ScheduledTask -TaskName "AfaqERP ZATCA" -Action $zatca -Trigger $hourly -Principal $service -Settings $zatcaLimit -Force | Out-Null

Write-Host "== 4/4 Restarting the web server" -ForegroundColor Cyan
Stop-ScheduledTask -TaskName "AfaqERP Web"
# Stopping the task does not always end the Python process that holds the port.
Get-CimInstance Win32_Process -Filter "Name = 'python.exe'" |
    Where-Object { $_.CommandLine -like "*manage.py serve*" } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
Start-Sleep -Seconds 2
Start-ScheduledTask -TaskName "AfaqERP Web"
Write-Host "ZATCA units (paused = nothing is sent to ZATCA):"
& $Py manage.py zatca_unit
Write-Host "Done. If the site does not open in a minute, look at $App\logs\web.log" -ForegroundColor Green
