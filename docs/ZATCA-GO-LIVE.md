# ZATCA Phase 2: going live in production

This guide covers the day Afaq ERP starts sending real invoices to ZATCA, and how the system behaves after that. Run every command in the project folder on the server, for example:

```powershell
cd C:\afaq
venv\Scripts\python.exe manage.py zatca_unit
```

## 1. Before go-live day

1. Onboard the server once with a production OTP from the Fatoora portal:
   `python manage.py zatca_onboard --environment production --otp 123456 --confirm-production`
2. Until go-live, pause the unit: `python manage.py zatca_unit --pause`. While it is paused, invoices can be issued but nothing is signed or sent to ZATCA.
3. **Keep a copy of `.env` off the server** (USB key or password manager). The unit's signing key is encrypted with `SECRET_KEY`. If that key is lost or changed, a new OTP and onboarding are needed.

## 2. Settings in `.env`

| Setting | Value |
|---|---|
| `ZATCA_PRODUCTION_URL` | `https://gw-fatoora.zatca.gov.sa/e-invoicing/core` |
| `COMPANY_NAME`, `COMPANY_VAT_NUMBER`, `COMPANY_CR_NUMBER` | As registered with ZATCA (VAT: 15 digits, starts and ends with 3) |
| `COMPANY_STREET`, `COMPANY_BUILDING_NO`, `COMPANY_DISTRICT`, `COMPANY_CITY`, `COMPANY_POSTAL_CODE` | The National Address (building number 4 digits, postal code 5 digits) |
| `DEBUG` | `False` |
| `ZATCA_AUTO_SEND` | `True` (the default): invoices are sent as soon as they are issued |

After changing `.env`, restart the web task: `Start-ScheduledTask "AfaqERP Web"` (or restart the VM).

## 3. Go-live day

1. Update the code: `powershell -ExecutionPolicy Bypass -File deploy\windows\update.ps1` (this takes a backup first).
2. Run the checklist: `python manage.py zatca_unit --check`. Every line must be `OK` except the unit line, which says the unit is paused and prints the command to resume it.
3. List the units and note the production unit's ID: `python manage.py zatca_unit`
4. Resume it: `python manage.py zatca_unit --resume ID --confirm-production`
5. Run the checklist again. It must end with **Ready for ZATCA production.** A `WARN` line does not block. Read it anyway: for example, a certificate that expires within 30 days.
6. Add the hourly retry task, once (Administrator PowerShell, in the project folder). New installs get it from `install.ps1`.

   ```powershell
   $service = New-ScheduledTaskPrincipal -UserId "NT AUTHORITY\NETWORK SERVICE" -LogonType ServiceAccount
   $limit = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 30) -StartWhenAvailable -MultipleInstances IgnoreNew
   $action = New-ScheduledTaskAction -Execute "$PWD\venv\Scripts\python.exe" -WorkingDirectory "$PWD" -Argument "manage.py zatca_send_pending"
   $hourly = New-ScheduledTaskTrigger -Once -At 12:05am -RepetitionInterval (New-TimeSpan -Hours 1)
   Register-ScheduledTask -TaskName "AfaqERP ZATCA" -Action $action -Trigger $hourly -Principal $service -Settings $limit -Force
   ```

7. Issue the first real invoice. Its ZATCA panel must say **Reported to ZATCA** for a simplified (B2C) invoice or **Cleared by ZATCA** for a standard (B2B) one.

To stop sending in an emergency: `python manage.py zatca_unit --pause`. Issued invoices then wait and are sent after `--resume`, either by the hourly task or by `python manage.py zatca_send_pending`.

## 4. What users see after go-live

| Situation | What happens |
|---|---|
| Simplified invoice (customer without a VAT number) issued | Signed and reported to ZATCA at once. It can be printed straight away. |
| Standard invoice (customer with a VAT number) issued | Signed and sent for clearance at once. **It cannot be printed until ZATCA has cleared it.** Until then the page shows "NOT CLEARED BY ZATCA" and hides the QR code, and the print button is disabled. |
| ZATCA cannot be reached | The invoice is still issued. It waits as "Signed, not sent", and the dashboard counts it. The hourly task sends it, or press **Send to ZATCA** on the invoice. Simplified invoices must reach ZATCA within 24 hours. |
| ZATCA rejects an invoice | The invoice page lists ZATCA's error codes. Usually the customer's address or VAT number is wrong: correct the customer, then press **Correct and send again**. The invoice is signed again (new UUID, next counter) and sent, and the rejected attempt is kept. If the amounts or lines are wrong, raise a credit note and issue a new invoice instead. |
| Credit note issued | Sent like an invoice. A credit note for a standard invoice also needs clearance before it is printed. |

## 5. Certificate renewal

`zatca_unit --check` warns 30 days before the production certificate expires, and fails once it has expired. To renew it, onboard again with a new OTP (step 1.1). The new unit starts its own invoice counter, and the old unit is paused automatically.
