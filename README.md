# Afaq ERP

Afaq ERP is an on-premise ERP for a Saudi building-maintenance company. It covers HR, payroll (GOSI and end of service), leave, loans, expenses, jobs and costing, invoicing with ZATCA e-invoicing (Phase 1 and Phase 2), work contracts for employees, quotations, and service contracts for customers (visits and payment schedule). The UI is in English and Arabic.

It is built with Django and PostgreSQL. It runs on one office server, either a Windows server (no Docker) or Docker on Linux.

This file is for the next developer, or the next chat, so work can continue without the history. Private client and server details are **not** in this public repo. They are kept outside Git in `company files/PROJECT-HANDOFF-PRIVATE.md` on the developer's machine.

---

## 1. Status at a glance (December 2026)

| Area | State |
|---|---|
| All modules below | Built with TDD. About 1,600 tests, ~99% coverage. Every module is mutation-checked ("break check") |
| ZATCA Phase 2 | Signing, XML, QR, onboarding, reporting and clearance. Sending on issue, B2B clearance hold, correct-and-resend for rejections, go-live checklist. Verified on ZATCA **Simulation**, then onboarded in **production** |
| ZATCA production | **Live since 17 Dec 2026.** `zatca_unit --check` reports "Ready for ZATCA production". Every issued invoice on the server is sent to ZATCA. The first real invoice had not been issued yet on 20 Dec 2026 (ICV 0). Steps and operations: [docs/ZATCA-GO-LIVE.md](docs/ZATCA-GO-LIVE.md) |
| Deployment | Installed on the client's Windows Server 2022 VM with `deploy/windows/install.ps1`. Waitress serves the app on port 8000 and starts at boot. Updated with `update.ps1`, which takes a backup first. Office PCs use it over the LAN |
| Server version | The server runs `7a0251b` (quotations), updated 20 Dec 2026. The commits below are pushed but **not yet on the server**: run `update.ps1` after office hours (§7) |
| Branch | All work is on `feature/hr-payroll`. `main` is behind |

**Recent changes (client requests, December 2026):**

| Commit | Change |
|---|---|
| `e114aa7` | Customer Arabic name required; invoice units, discount per line, add/delete lines, live totals; `service_contracts` app |
| `7a0251b` | `quotations` app: an accepted quotation becomes one job, service contract or draft invoice. Decimal point in Arabic |
| `96a68b4` | Amount before VAT on each invoice and quotation line (form and print) |
| `37ea156` | A service contract holds several services, each with its own first visit and number of visits. A quotation can be for a service contract; when accepted it fills the contract form |
| `a87e1a5` | **Lists** page: users keep the services, expense categories and departments (add, rename, hide). Services are no longer fixed in the code. Units stay fixed, because each has a ZATCA unit code |
| latest | An invoice or credit note gets the **day it is issued** as its date (sent to ZATCA and in the QR). Before, a draft kept the date it was made, with the time of issue |

---

## 2. Tech stack

- **Python 3.14**, **Django 6.1**, **PostgreSQL 18** (`psycopg` 3).
- **django-simple-history** keeps an audit trail of model changes.
- **openpyxl** handles Excel export and import. **qrcode** draws the invoice QR. **lxml** and **cryptography** handle ZATCA XML and signing (secp256k1).
- **hijridate** converts dates to Hijri on contracts.
- Production web server:
  - **Waitress** on Windows (`manage.py serve`), with **WhiteNoise** for static files.
  - **Gunicorn + Nginx** in Docker.
- Tests use **pytest**, pytest-django, factory-boy and pytest-cov.
- Settings come from **django-environ**: everything secret or site-specific is in `.env` (see `.env.example`).

---

## 3. Modules (Django apps)

| App | What it does |
|---|---|
| `core` | Dashboard, sidebar and layout, money helpers, validators, health check (`/health/`), **Lists** page (services, expense categories, departments: add, rename, hide), `seed_demo` command, `serve` command (Waitress) |
| `hr` | Employees: personal and iqama data, documents, contract terms, salary components |
| `payroll` | Monthly payroll runs and payslips, GOSI (rates seeded by migration), end-of-service benefit (EOSB), approval flow, payslip print |
| `leave` | Leave types (seeded), requests and approvals. Unpaid leave and sick-leave pay tiers feed payroll. Weekends are excluded |
| `loans` | Employee loans and advances. Repayments are deducted in payroll, capped at `LOAN_MAX_DEDUCTION_PERCENT` (Labour Law Art. 92) |
| `expenses` | Expenses with receipt uploads (private, permission-checked downloads), categories, link to jobs |
| `customers` | Customers (B2B with VAT number and national address, or B2C). The **Arabic name is required** (invoices cannot be issued without it); the English name and mobile are optional. CR number, unified national number and secondary number. ZATCA takes one buyer ID: the CR number (`CRN`), else the unified number (`700`) |
| `jobs` | Maintenance jobs, materials, labour, and job costing and profit. The services list (`ServiceType`, English + Arabic name) is kept by the users on the Lists page; jobs, visits and quotations store the service code |
| `service_contracts` | Service contracts with customers: period (12 months by default), one or more services (each with its own first visit and number of visits, spread to the end of the contract), and a payment schedule that must add up to the total. A visit becomes a job, a payment becomes a **draft** invoice (a person issues it). Extend, renew, cancel. Not the same as `contracts` |
| `quotations` | Prices offered before the work: same lines as an invoice, printed in Arabic and English. Draft → sent → accepted / rejected (or expired); Revise reopens it. A quotation is for a job/invoice or for a service contract (services table, duration). An accepted quotation becomes **one** job, service contract or draft invoice. Never sent to ZATCA |
| `invoicing` | Tax invoices and simplified invoices (dated the day they are issued; units, discount per line, amount before VAT per line, add/delete lines with live totals), credit notes, payments, customer statements, aging, VAT return, paginated list with a ZATCA status column |
| `zatca` | ZATCA Phase 2: UBL XML, hash chain (PIH/ICV), XAdES signing, Phase 2 QR, CSR, onboarding API client, compliance samples, reporting (B2C) and clearance (B2B), "pending to ZATCA" warning |
| `contracts` | Bilingual (EN/AR) work contracts for employees or candidates. Flow: draft → pending → approved / rejected / cancelled. Clauses are frozen on approval. Includes Hijri dates, Excel export, attachments and a "PREVIEW COPY" watermark until approval |
| `dataimport` | Excel/CSV import of employees, customers and salaries |
| `backups` | `manage.py backup` and `restore` (pg_dump plus uploaded files, verified, pruned to `BACKUP_KEEP`). A dashboard warning appears if no backup ran in 36 h |
| `security` | Login audit (`LoginEvent`), brute-force lockout (5 failures per username or 20 per IP lock for 15 min), idle session timeout, admin at a hidden URL (`ADMIN_URL`) |
| `tools/` | `i18n.py` (Arabic translations), `break_check.py` (mutation testing) |

**Roles** (demo groups created by `seed_demo`): HR, Accountant, Coordinator, Manager. The Manager approves payroll, loans and contracts. Whoever creates or submits a contract cannot approve it.

---

## 4. Local development (Windows)

```powershell
# one time
python -m venv venv                      # always "venv" (not ".venv")
venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env                   # then edit DB_*, DEBUG=True, SECRET_KEY
venv\Scripts\python.exe manage.py migrate
venv\Scripts\python.exe manage.py seed_demo     # demo data + demo users
venv\Scripts\python.exe manage.py runserver
```

**Demo logins** (from `seed_demo`): `hr_demo`, `accountant_demo`, `coordinator_demo`, `manager_demo`. Password: `Demo@12345`. They exist only in development; never run `seed_demo` on the client server.

---

## 5. Tests and the break check

```powershell
venv\Scripts\python.exe -m pytest                       # full suite (about 1,600 tests)
venv\Scripts\python.exe -m pytest core/tests -q         # one app
venv\Scripts\python.exe -u tools\break_check.py core zatca   # mutation check for apps
```

**Working rules for this repo:**

1. **TDD for every feature.** Write a failing test first, then the unit and integration tests, then the code.
2. **Break check after every feature.**
   - Each app has `tests/mutations.py`, a list of deliberate bugs written as `(title, file, original, broken)`.
   - `tools/break_check.py` applies each bug and runs that app's tests. Every mutation must make a test fail.
   - Before starting, make sure no other `pytest` or `break_check` is running. They share the test database.
   - If a run is interrupted, `.break_check_journal.json` holds the original file. The next run calls `recover()`, and you can also restore by hand:

     ```powershell
     venv\Scripts\python.exe -c "import sys; sys.path.insert(0,'.'); from tools.break_check import recover; recover()"
     ```
   - **Never commit while a mutation is applied.**
3. **Never use `django_db(transaction=True)`.** Its flush removes data-migration rows (GOSI rates, leave types) from the reused test database. Use a scratch database instead, as in `backups/tests/test_real_postgres.py`.
4. **New UI strings** need Arabic:
   - Run `venv\Scripts\python.exe tools\i18n.py update`, then `translate`, then `compile`, with entries in `tools/ar_translations.py`.
   - Plural entries need 6 Arabic forms.
   - `core/tests/test_i18n.py` fails if a translation is missing.
5. On Windows, write multi-line edits as script files. Heredocs piped into `python -` hang, and very long commands are rejected.

Mutation counts per app (December 2026):

| App | Mutations |
|---|---|
| core | 139 |
| zatca | 206 |
| invoicing | 152 |
| service_contracts | 115 |
| quotations | 91 |
| contracts | 65 |
| payroll | 59 |
| jobs | 68 |
| dataimport | 51 |
| leave | 48 |
| expenses | 38 |
| loans | 36 |
| backups | 34 |
| hr | 28 |
| security | 28 |
| customers | 30 |
| tools | 8 |

All are caught at their last run. In December 2026 `service_contracts`, `quotations`, `invoicing`, `jobs` and the new `core` mutations were re-run after the latest changes.

---

## 6. Configuration (`.env`)

The template is `.env.example`. These are the important keys:

| Key | Purpose |
|---|---|
| `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` | Django basics. `manage.py serve` refuses to start with `DEBUG=True` |
| `ADMIN_URL` | Hidden admin path, for example `manage-xxxxxx/`. `/admin/` intentionally returns 404 |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | PostgreSQL connection |
| `HTTPS` | Set `True` only once TLS is in front: it turns on secure cookies, HSTS and the SSL redirect |
| `COMPANY_*` | Seller identity printed on invoices, contracts and the ZATCA XML (name EN/AR, VAT, CR, national address, phone, representative, logo) |
| `ZATCA_SANDBOX_URL`, `ZATCA_SIMULATION_URL`, `ZATCA_PRODUCTION_URL` | ZATCA API base URLs. An empty value means the environment is refused |
| `ZATCA_ORGANIZATION_NAME`, `ZATCA_BRANCH`, `ZATCA_LOCATION`, `ZATCA_INDUSTRY`, `ZATCA_INVOICE_TYPES` | CSR fields for onboarding |
| `ZATCA_AUTO_SEND` | `True` (default): an invoice is signed and sent to ZATCA as soon as it is issued, while an onboarded unit is in use |
| `BACKUP_DIR`, `BACKUP_KEEP`, `PG_BIN_DIR` | Backups. `PG_BIN_DIR` is the PostgreSQL `bin` folder on Windows |
| `SERVE_HOST`, `SERVE_PORT`, `SERVE_THREADS` | Waitress (Windows) |
| `EMAIL_*` | SMTP for password-reset mail. Empty means mails print to the console |
| `LOAN_MAX_DEDUCTION_PERCENT`, `SESSION_IDLE_MINUTES` | Business and security limits |

`.env` must never be committed. It is in `.gitignore`.

---

## 7. Deployment

### Windows server, no Docker (the client's setup)

The full guide is [docs/INSTALL-WINDOWS.md](docs/INSTALL-WINDOWS.md).

| File | What it does |
|---|---|
| `deploy/windows/install.ps1` | Run as Administrator. On the first run it creates `.env` from the template with a random key and opens Notepad. On the second run it creates the venv, database and user, migrates, collects static files, creates two scheduled tasks as `NETWORK SERVICE`, opens the firewall to the local subnet only, starts the server and checks `/health/` |
| `deploy/windows/start.ps1` | Run at boot by the task **AfaqERP Web**. It loops: `migrate`, `collectstatic`, then `manage.py serve`. Output goes to `logs\web.log` (rotated at 10 MB) |
| `deploy/windows/update.ps1` | First runs `manage.py backup` to `BACKUP_DIR`, and **stops if the backup fails**. Then `git pull --ff-only`, `pip install`, and a restart of the web task. It also kills a leftover `manage.py serve` process. Existing data is kept, because migrations only add or change what the new version needs |

- **AfaqERP Backup** runs `manage.py backup` nightly at 02:00.
- First administrator: `venv\Scripts\python.exe manage.py createsuperuser`.
- Change a password: `manage.py changepassword <user>`.
- Scripts target Windows PowerShell 5.1 and are ASCII only.

### Docker on Linux

The guide is [docs/INSTALL.md](docs/INSTALL.md). It uses `Dockerfile`, `docker-compose.yml`, `deploy/nginx.conf` and `deploy/entrypoint.sh`. This path is written and tested by guard-rail tests, but **it has never been run on a real server**.

---

## 8. ZATCA e-invoicing: how it works

1. **Generate.** An issued invoice becomes a `ZatcaDocument` with UBL 2.1 XML.
   - The hash chain uses PIH and ICV.
   - It is signed with the unit's key (secp256k1, XAdES).
   - It gets a Phase 2 QR (tags 1–9).
   - The logic is in `zatca/services.generate`, `xml_builder.py`, `signing.py` and `qr.py`.
2. **Onboarding** (`manage.py zatca_onboard --environment simulation|production --otp 123456`):
   - The CSR (`csr.py`) is identical to the ZATCA SDK's output.
   - Steps: compliance CSID → compliance sample invoices (`samples.py`) → production CSID.
   - Production also needs `--confirm-production`. `--resume UNIT_ID` retries the compliance checks.
3. **Submit** (`zatca/services.submit`):
   - Simplified (B2C) invoices go to **reporting**, within 24 h.
   - Standard (B2B) invoices go to **clearance**, and ZATCA returns a cleared XML.
   - The dashboard warns when invoices are still pending (`pending_summary`).
4. **Sending on issue** (`services.send_now`, called by the issue view). While an onboarded unit is in use, issuing an invoice signs and sends it at once. Paused or demo units send nothing. If ZATCA cannot be reached, the invoice stays issued and waits. `manage.py zatca_send_pending` (the hourly task **AfaqERP ZATCA**) sends what is waiting.
5. **B2B clearance hold** (`services.clearance_hold`). A standard invoice or its credit note cannot be printed until ZATCA clears it. The page shows "NOT CLEARED BY ZATCA" and hides the QR code.
6. **Rejections** (`services.resend`, the "Correct and send again" button). The buyer's details are copied again from the corrected customer. The invoice is then signed as a new document (new UUID, next ICV, same chain) and sent. Each rejected attempt is kept as a `ZatcaRejection`.
7. **Units** (`manage.py zatca_unit`): list, `--pause`, `--resume ID [--confirm-production]`, and `--check`, the go-live checklist (unit, certificate expiry, production URL, seller address, DEBUG, auto-send, waiting invoices).

Live findings from the Simulation environment, kept in the code and tests:

- API base: `https://gw-fatoora.zatca.gov.sa/e-invoicing/{developer-portal|simulation|core}`.
- Headers: `OTP`, `Accept-Version: V2`, and Basic auth `CSID:secret`.
- ZATCA never answers the standard debit-note compliance sample. This is tolerated.
- A re-sent sample answers 406 "Submitted before". This is treated as passed.
- **The production CSID is issued only once per OTP.** The code saves the token before parsing anything. Never request it twice.
- Errors come in two shapes: `{"errorCode","errorCategory","errorMessage"}` or `{"errors":[{code,message}]}`. `describe()` handles both.

Golden tests compare against the official SDK sample (`zatca/tests/test_sdk_compat.py`). The SDK itself sits in `zatca_sdk/`, which is git-ignored.

---

## 9. Open work (next steps)

**ZATCA:**

1. Go-live is **done** (17 Dec 2026). Confirm that the first real invoice shows "Reported to ZATCA" (B2C) or "Cleared by ZATCA" (B2B). If it is rejected, use "Correct and send again" (see docs/ZATCA-GO-LIVE.md §4).
2. **Never issue test invoices on the server.** Every issued invoice is real. Emergency stop: `manage.py zatca_unit --pause`.
3. Certificate renewal is manual: `zatca_unit --check` warns 30 days before expiry, and renewal means a new OTP and onboarding.

**Deployment and operations:**

- Backup disk: a second VHDX on the host's D: drive (`D:\Afaq ERP Backups`), seen in the VM as `E:` with `BACKUP_DIR=E:/Afaq ERP Backups` (docs/INSTALL-WINDOWS.md §5). Added on 21 Dec 2026. The next `update.ps1` writes the first backup there; then check that the nightly backups land on `E:` too.
- Update the server to the latest commit (see the table in §1), after office hours, then follow the checks in docs/INSTALL-WINDOWS.md §4.
- Ask the client's IT for a DHCP reservation for the VM's IP, so the office address does not change.
- The VM locks itself after 5 minutes idle. Sign out or lock it after use; never shut it down.
- Copy backups off the server (NAS, USB or cloud). D: is still the same physical machine.
- SMTP for password-reset emails.
- HTTPS for the office network (optional on a closed LAN).
- Move stable work to `main` and let the server track a stable branch.
- `install.ps1` should check that `.env` contains `SECRET_KEY`. Today a half-pasted `.env` fails later at `migrate`.

**Features:**

- Units (PCS, KG, LM ...) are still a fixed list. Making them editable needs a ZATCA unit code for each new unit; build it only if the client asks.
- After updating a server to this version: add the Arabic name to existing customers (no new invoice without it), and give the user groups the `service contract` and `quotation` permissions in Admin. The update migrations move each existing contract's service onto its visits and turn the fixed services into the services list; nothing to do by hand. To let a group keep the lists, give it the add/change permissions of `service`, `expense category` and `department`.

**Quality:**

- None open.

**Security (offered, not built):**

- Attempts made during a lockout extend it.
- There is no admin "unlock user" button. For now, delete that user's failed `LoginEvent` rows in the shell.

**Business items to confirm with the client:**

- Salary bank file (WPS).
- Holidays calendar.
- Whether EOSB is reduced by an outstanding loan.
- The client's lawyer must approve the contract clause template.

---

## 10. Repository map

```
config/            settings.py (all env-driven), urls.py, wsgi.py
core/ hr/ payroll/ leave/ loans/ expenses/ customers/ jobs/
invoicing/ quotations/ zatca/ contracts/ service_contracts/
dataimport/ backups/ security/                                Django apps (each with tests/ and tests/mutations.py)
templates/ static/ locale/                                    shared templates, CSS/JS/logo, Arabic .po/.mo
deploy/windows/    install.ps1, start.ps1, update.ps1
deploy/            Docker: nginx.conf, entrypoint.sh (+ Dockerfile, docker-compose.yml at root)
docs/              INSTALL-WINDOWS.md, INSTALL.md
tools/             i18n.py, ar_translations.py, break_check.py
core/lists.py      Lists page (services, expense categories, departments); core/codes.py makes their codes
company files/     PRIVATE client documents and handoff notes. Git-ignored, never commit
zatca_sdk/         ZATCA Java SDK and manual. Git-ignored
```
