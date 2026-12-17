#Requires -RunAsAdministrator
# Afaq ERP - first installation on a Windows server without Docker.
#
# Run in an Administrator PowerShell from the project folder (e.g. C:\afaq):
#     powershell -ExecutionPolicy Bypass -File deploy\windows\install.ps1
#
# First run: creates .env and opens it in Notepad - fill it in, save, run again.
# Second run: creates the database, tables, static files, the scheduled tasks
# ("AfaqERP Web" at boot, "AfaqERP Backup" nightly 02:00, "AfaqERP ZATCA"
# hourly) and the firewall rule, then starts the server. Safe to run again.
# Written for Windows PowerShell 5.1 (the version that ships with Windows Server).

$ErrorActionPreference = "Stop"
$App = (Resolve-Path "$PSScriptRoot\..\..").Path
Set-Location $App
$Utf8 = New-Object System.Text.UTF8Encoding $false     # .env without BOM (Arabic company name)

function Invoke-Native {
    # Run a program and stop if it fails (PowerShell 5.1 does not stop on its own).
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

Write-Host "== 1/6 Python environment" -ForegroundColor Cyan
if (-not (Test-Path "venv\Scripts\python.exe")) { Invoke-Native "python" @("-m", "venv", "venv") }
$Py = "$App\venv\Scripts\python.exe"
Invoke-Native $Py @("-m", "pip", "install", "--upgrade", "pip")
Invoke-Native $Py @("-m", "pip", "install", "-r", "requirements.txt")

Write-Host "== 2/6 Settings (.env)" -ForegroundColor Cyan
if (-not (Test-Path ".env")) {
    $secret = (& $Py -c "import secrets; print(secrets.token_urlsafe(50))").Trim()
    $text = [IO.File]::ReadAllText("$App\.env.example", $Utf8)
    $text = $text.Replace("SECRET_KEY='change-me'", "SECRET_KEY='$secret'")
    [IO.File]::WriteAllText("$App\.env", $text, $Utf8)
    Write-Host "Created .env. Fill in DB_PASSWORD, ALLOWED_HOSTS, COMPANY_* and ZATCA_*," -ForegroundColor Yellow
    Write-Host "save it, close Notepad and run this script again." -ForegroundColor Yellow
    Start-Process notepad.exe "$App\.env" -Wait
    exit 1
}
$settings = Read-DotEnv
if ((Get-Setting $settings "DEBUG" "False") -ne "False") { throw "Set DEBUG=False in .env" }
if ((Get-Setting $settings "DB_PASSWORD" "change-me") -eq "change-me") { throw "Set DB_PASSWORD in .env" }

Write-Host "== 3/6 Database" -ForegroundColor Cyan
$pgBin = Get-Setting $settings "PG_BIN_DIR" "C:/Program Files/PostgreSQL/18/bin"
$psql = Join-Path $pgBin "psql.exe"
if (-not (Test-Path $psql)) { throw "psql.exe not found in $pgBin - install PostgreSQL 18 or set PG_BIN_DIR" }
$dbName = Get-Setting $settings "DB_NAME" "afaq_db"
$dbUser = Get-Setting $settings "DB_USER" "afaq_user"
$dbPassword = $settings["DB_PASSWORD"].Replace("'", "''")
$secure = Read-Host "Password of the 'postgres' user (chosen when PostgreSQL was installed)" -AsSecureString
$env:PGPASSWORD = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure))
try {
    $psqlArgs = @("-U", "postgres", "-h", "localhost", "-v", "ON_ERROR_STOP=1", "-tA", "-c")
    $roleExists = & $psql @psqlArgs "SELECT 1 FROM pg_roles WHERE rolname = '$dbUser'"
    if ($LASTEXITCODE -ne 0) { throw "Cannot connect to PostgreSQL as postgres (wrong password?)" }
    if ($roleExists -ne "1") {
        Invoke-Native $psql ($psqlArgs + "CREATE ROLE $dbUser LOGIN PASSWORD '$dbPassword'")
    } else {
        Invoke-Native $psql ($psqlArgs + "ALTER ROLE $dbUser PASSWORD '$dbPassword'")
    }
    $dbExists = & $psql @psqlArgs "SELECT 1 FROM pg_database WHERE datname = '$dbName'"
    if ($dbExists -ne "1") {
        Invoke-Native $psql ($psqlArgs + "CREATE DATABASE $dbName OWNER $dbUser ENCODING 'UTF8' TEMPLATE template0")
    }
} finally {
    Remove-Item Env:PGPASSWORD -ErrorAction SilentlyContinue
}

Write-Host "== 4/6 Tables and static files" -ForegroundColor Cyan
Invoke-Native $Py @("manage.py", "migrate", "--noinput")
Invoke-Native $Py @("manage.py", "collectstatic", "--noinput")

Write-Host "== 5/6 Service account and scheduled tasks" -ForegroundColor Cyan
# The server runs as NETWORK SERVICE (no password to manage, no admin rights).
# It may read the code but only write to its own data folders. S-1-5-20 = NETWORK SERVICE.
$mediaRoot = Get-Setting $settings "MEDIA_ROOT" ""
$backupDir = Get-Setting $settings "BACKUP_DIR" ""
foreach ($dir in @("logs", "media", "backups_data", "staticfiles")) {
    New-Item -ItemType Directory -Force $dir | Out-Null
    Invoke-Native "icacls" @($dir, "/grant", "*S-1-5-20:(OI)(CI)M", "/Q")
}
foreach ($dir in @($mediaRoot, $backupDir)) {
    if ($dir) {
        New-Item -ItemType Directory -Force $dir | Out-Null
        Invoke-Native "icacls" @($dir, "/grant", "*S-1-5-20:(OI)(CI)M", "/Q")
    }
}
# .env holds the passwords: only Administrators, SYSTEM and the service may read it.
Invoke-Native "icacls" @(".env", "/inheritance:r", "/grant:r", "*S-1-5-32-544:F", "*S-1-5-18:F", "*S-1-5-20:R", "/Q")

$service = New-ScheduledTaskPrincipal -UserId "NT AUTHORITY\NETWORK SERVICE" -LogonType ServiceAccount
$runForever = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -StartWhenAvailable `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$web = New-ScheduledTaskAction -Execute "powershell.exe" -WorkingDirectory $App `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$App\deploy\windows\start.ps1`""
$atBoot = New-ScheduledTaskTrigger -AtStartup
Register-ScheduledTask -TaskName "AfaqERP Web" -Action $web -Trigger $atBoot -Principal $service -Settings $runForever -Force | Out-Null

$backupLimit = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Hours 2) -StartWhenAvailable `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
$backup = New-ScheduledTaskAction -Execute $Py -WorkingDirectory $App -Argument "manage.py backup"
$nightly = New-ScheduledTaskTrigger -Daily -At 2:00am
Register-ScheduledTask -TaskName "AfaqERP Backup" -Action $backup -Trigger $nightly -Principal $service -Settings $backupLimit -Force | Out-Null

# Invoices that could not reach ZATCA when issued (24-hour limit for simplified ones). Does nothing while
# no onboarded unit is in use.
$zatcaLimit = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 30) -StartWhenAvailable `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$zatca = New-ScheduledTaskAction -Execute $Py -WorkingDirectory $App -Argument "manage.py zatca_send_pending"
$hourly = New-ScheduledTaskTrigger -Once -At 12:05am -RepetitionInterval (New-TimeSpan -Hours 1)
Register-ScheduledTask -TaskName "AfaqERP ZATCA" -Action $zatca -Trigger $hourly -Principal $service -Settings $zatcaLimit -Force | Out-Null

Write-Host "== 6/6 Firewall and start" -ForegroundColor Cyan
$port = Get-Setting $settings "SERVE_PORT" "8000"
Get-NetFirewallRule -DisplayName "Afaq ERP" -ErrorAction SilentlyContinue | Remove-NetFirewallRule
New-NetFirewallRule -DisplayName "Afaq ERP" -Direction Inbound -Protocol TCP -LocalPort $port -RemoteAddress LocalSubnet -Action Allow | Out-Null

Start-ScheduledTask -TaskName "AfaqERP Web"
$ok = $false
foreach ($i in 1..30) {
    Start-Sleep -Seconds 2
    try {
        $r = Invoke-WebRequest "http://localhost:$port/health/" -UseBasicParsing -TimeoutSec 5
        if ($r.StatusCode -eq 200) { $ok = $true; break }
    } catch { }
}
if ($ok) {
    Write-Host "Afaq ERP is running: http://$($env:COMPUTERNAME):$port/" -ForegroundColor Green
    Write-Host "First time only - create the first administrator:  venv\Scripts\python.exe manage.py createsuperuser"
} else {
    Write-Host "The server did not answer. Look at $App\logs\web.log" -ForegroundColor Red
    Write-Host "(ALLOWED_HOSTS in .env must include localhost)"
    exit 1
}
