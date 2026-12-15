# Afaq ERP - started at every boot by the "AfaqERP Web" scheduled task
# (created by install.ps1). Brings the tables and static files up to date,
# then runs the web server, and starts it again if it ever stops.
# Everything is written to logs\web.log.

$App = (Resolve-Path "$PSScriptRoot\..\..").Path
Set-Location $App
New-Item -ItemType Directory -Force logs | Out-Null
$env:PYTHONUTF8 = "1"            # Arabic text in the log stays readable
$env:PYTHONUNBUFFERED = "1"      # lines reach the log at once

# Keep the log small: start a new one when it passes 10 MB (one old copy kept).
$log = "$App\logs\web.log"
if ((Test-Path $log) -and (Get-Item $log).Length -gt 10MB) {
    Move-Item $log "$log.1" -Force
}

function Write-Log($text) {
    [IO.File]::AppendAllText($log, "$(Get-Date -Format s) $text`r`n")
}

while ($true) {
    Write-Log "updating tables and static files"
    cmd /c "venv\Scripts\python.exe manage.py migrate --noinput >> logs\web.log 2>&1"
    cmd /c "venv\Scripts\python.exe manage.py collectstatic --noinput >> logs\web.log 2>&1"
    Write-Log "starting web server"
    cmd /c "venv\Scripts\python.exe manage.py serve >> logs\web.log 2>&1"
    Write-Log "web server stopped (exit $LASTEXITCODE) - starting again in 10 seconds"
    Start-Sleep -Seconds 10
}
