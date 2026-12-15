#Requires -RunAsAdministrator
# Afaq ERP - install a new version from GitHub.
#
#     powershell -ExecutionPolicy Bypass -File deploy\windows\update.ps1
#
# Take a backup first if the update is large:  venv\Scripts\python.exe manage.py backup
# Tables and static files are updated by start.ps1 when the server starts again.

$ErrorActionPreference = "Stop"
$App = (Resolve-Path "$PSScriptRoot\..\..").Path
Set-Location $App

function Invoke-Native {
    param([string]$Program, [string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Program $($Arguments -join ' ') failed (exit $LASTEXITCODE)" }
}

Invoke-Native "git" @("pull", "--ff-only")
Invoke-Native "$App\venv\Scripts\python.exe" @("-m", "pip", "install", "-r", "requirements.txt")

Write-Host "Restarting the web server..."
Stop-ScheduledTask -TaskName "AfaqERP Web"
# Stopping the task does not always end the Python process that holds the port.
Get-CimInstance Win32_Process -Filter "Name = 'python.exe'" |
    Where-Object { $_.CommandLine -like "*manage.py serve*" } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
Start-Sleep -Seconds 2
Start-ScheduledTask -TaskName "AfaqERP Web"
Write-Host "Done. If the site does not open in a minute, look at $App\logs\web.log" -ForegroundColor Green
