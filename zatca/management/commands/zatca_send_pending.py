"""Sign and send every issued invoice that has not reached ZATCA yet (e.g. ZATCA was offline at issue time).

    python manage.py zatca_send_pending

Safe to run on a schedule: it does nothing while no onboarded unit is in use, and never sends a document twice.
Fails (exit code 1) when an invoice could not be sent or was rejected, so a scheduled task shows it.
"""

from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

from zatca import services
from zatca.models import ZatcaDocument


class Command(BaseCommand):
    help = "Send issued invoices that have not been sent to ZATCA yet."

    def handle(self, *args, **options):
        pending = list(services.pending_invoices().order_by("issued_at", "pk"))
        if not pending:
            self.stdout.write("Nothing to send.")
            return
        sent = failed = 0
        for invoice in pending:
            try:
                doc = services.send_now(invoice)
            except ValidationError as exc:
                failed += 1
                self.stdout.write(f"{invoice.number}: {' '.join(exc.messages)}")
                continue
            if doc is None:
                continue
            if doc.status == ZatcaDocument.Status.REJECTED:
                failed += 1
            else:
                sent += 1
            self.stdout.write(f"{invoice.number}: {doc.get_status_display()}")
        self.stdout.write(f"{sent} sent.")
        if failed:
            raise CommandError(f"{failed} not accepted: open these invoices in Afaq ERP and correct them.")
