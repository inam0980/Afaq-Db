# Afaq ERP: installing on a Windows server (no Docker)

This guide is for whoever installs and maintains the Windows server or VM that runs Afaq ERP. It covers Windows Server 2016, 2019, 2022 and 2025. If you use the Docker setup instead, see [INSTALL.md](INSTALL.md).

| Part | What it is |
|---|---|
| Web server | Waitress (`manage.py serve`), started at boot by the scheduled task **AfaqERP Web** |
| Static files | WhiteNoise, built in (no Nginx/IIS needed) |
| Database | PostgreSQL 18 on the same machine |
| Backup | The scheduled task **AfaqERP Backup** runs every night at 02:00 |
| Account | Both tasks run as `NETWORK SERVICE`, which has no password and no admin rights |

## 1. Prepare the machine (once)

1. **Fixed IP address.** Office PCs open the ERP by its IP, so the IP must never change. Ask IT for a DHCP reservation on the router or DHCP server, or set a static IP.
2. **Time zone:** run `tzutil /s "Arab Standard Time"`. Invoice and ZATCA times depend on it.
3. **Install these:**
   - **Git for Windows**, with the default options.
   - **Python 3.14 (64-bit).** Tick *Add python.exe to PATH*, then under *Customize* tick *Install for all users*.
   - **PostgreSQL 18** (EDB installer). Keep port 5432. Choose a strong password for the `postgres` user and write it down. Stack Builder is not needed.
4. **Internet access to ZATCA:** `curl.exe -I https://gw-fatoora.zatca.gov.sa` must get an answer.

## 2. Get the code

Use a **read-only** GitHub token, not a personal password. To create one, go to GitHub → Settings → Developer settings → Fine-grained tokens, then set:

- Repository: only this one.
- Contents: **Read-only**.

Then clone the code in an **Administrator** PowerShell:

```powershell
cd C:\
git clone -b feature/hr-payroll https://github.com/inam0980/Afaq-Db.git afaq
cd C:\afaq
```

When Git asks for a password, paste the token.

## 3. Install

In an **Administrator** PowerShell:

```powershell
cd C:\afaq
powershell -ExecutionPolicy Bypass -File deploy\windows\install.ps1
```

**First run.** The script creates `.env` with a random `SECRET_KEY` and opens it in Notepad. Fill it in, then save:

| Setting | What to put |
|---|---|
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1,<server IP>,<server name>`, for example `localhost,127.0.0.1,192.168.1.86,AFAQ-ERP` |
| `DB_PASSWORD` | A new strong password for the ERP's own database user (not the `postgres` one) |
| `ADMIN_URL` | Something hard to guess, for example `manage-7f3k/` |
| `COMPANY_*` | The real company name, VAT number, CR number and national address |
| `ZATCA_*` | The ZATCA environment URL, organisation, branch and location |
| `PG_BIN_DIR` | `C:/Program Files/PostgreSQL/18/bin` (the default) |
| `BACKUP_DIR` | A backup folder, for example `C:/afaq-backups` (empty means `C:\afaq\backups_data`) |
| `SERVE_PORT` | `8000` (the default) |

**Second run.** Run the same command again. It asks once for the `postgres` password, then:

1. creates the database and its user;
2. creates the tables and static files;
3. creates the tasks **AfaqERP Web** and **AfaqERP Backup**;
4. opens the port in the Windows firewall for the office network only;
5. starts the server and checks that it responds.

The script can safely be run again.

Create the first administrator:

```powershell
venv\Scripts\python.exe manage.py createsuperuser
```

Users can then open `http://<server IP>:8000/` from any office PC.

## 4. Daily operation

| Task | How |
|---|---|
| Check that it is running | Open `http://localhost:8000/health/`; it shows `"status": "ok"` |
| Errors / log | `C:\afaq\logs\web.log` |
| Restart | Task Scheduler → **AfaqERP Web** → End, then Run (or reboot) |
| Backups | The `BACKUP_DIR` folder; `backup.log` in that folder lists each night's result |
| Manual backup | `venv\Scripts\python.exe manage.py backup` |
| Install a new version | `powershell -ExecutionPolicy Bypass -File deploy\windows\update.ps1` |

**Copy the backups off this machine.** A backup that stays on the same server is lost along with it. That includes a VM whose host server fails, is stolen or is hit by ransomware. Copy `BACKUP_DIR` to a NAS, a USB disk or cloud storage every day.

## 5. Notes for a Hyper-V virtual machine

- Set **Automatic Start Action** to *Always start* and **Automatic Stop Action** to *Shut down*. The ERP then starts again after a power cut.
- Give the network adapter a **static MAC address**: VM Settings → Network Adapter → Advanced Features. A DHCP reservation then always matches.
- Take a Hyper-V checkpoint before a large update, and delete it afterwards. Checkpoints are not backups.
- Do not join the VM to the domain unless IT wants to manage it.
