"""The ZATCA e-invoicing units on this server: list them, pause or resume one, run the go-live checklist.

    python manage.py zatca_unit                                      # list
    python manage.py zatca_unit --pause                              # nothing is signed or sent
    python manage.py zatca_unit --resume 1 --confirm-production      # go live with unit 1
    python manage.py zatca_unit --check                              # go-live checklist

While no unit is in use, invoices can still be issued but are not signed or sent to ZATCA.
"""

from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

from zatca import services
from zatca.models import EgsUnit


class Command(BaseCommand):
    help = "List, pause or resume ZATCA e-invoicing units, and check readiness for production."

    def add_arguments(self, parser):
        action = parser.add_mutually_exclusive_group()
        action.add_argument("--pause", action="store_true", help="Stop signing and sending (all units).")
        action.add_argument("--resume", type=int, metavar="UNIT_ID", help="Use this unit (the others are paused).")
        action.add_argument("--check", action="store_true", help="Go-live checklist for ZATCA production.")
        parser.add_argument("--confirm-production", action="store_true",
                            help="Required to resume a production unit: real invoices are signed and sent.")

    def handle(self, *args, **options):
        if options["pause"]:
            count = services.pause_units()
            self.stdout.write(self.style.WARNING(f"{count} unit(s) paused. Nothing is signed or sent to ZATCA."))
        elif options["resume"]:
            self._resume(options["resume"], options["confirm_production"])
        elif options["check"]:
            self._check()
        else:
            self._list()

    def _list(self):
        in_use = services.active_unit()
        units = EgsUnit.objects.order_by("pk")
        if not units:
            self.stdout.write("No e-invoicing unit yet. Onboard one with: python manage.py zatca_onboard")
        for egs in units:
            state = "IN USE" if egs == in_use else ("standby" if egs.is_active else "paused")
            onboarded = f"onboarded {egs.onboarded_at:%Y-%m-%d}" if egs.is_onboarded else (
                "demo" if egs.is_demo else "not onboarded")
            self.stdout.write(f"{egs.pk}  {egs.name}  {egs.get_environment_display()}  {onboarded}  "
                              f"{state}  ICV {egs.last_icv}")

    def _resume(self, pk, confirmed):
        egs = EgsUnit.objects.filter(pk=pk).first()
        if egs is None:
            raise CommandError(f"No e-invoicing unit with ID {pk}.")
        if egs.environment == EgsUnit.Environment.PRODUCTION and not confirmed:
            raise CommandError("This is a production unit: every invoice issued from now on is signed and sent "
                               "to ZATCA for real. Add --confirm-production to go ahead.")
        try:
            services.resume_unit(egs)
        except ValidationError as exc:
            raise CommandError(" ".join(exc.messages)) from exc
        self.stdout.write(self.style.SUCCESS(f"{egs} is in use. New invoices are signed and sent with it."))

    def _check(self):
        results = services.golive_checklist()
        for level, text in results:
            self.stdout.write(f"{level:<4} {text}")
        failed = sum(level == "FAIL" for level, _ in results)
        if failed:
            raise CommandError(f"Not ready for ZATCA production: {failed} check(s) failed.")
        self.stdout.write(self.style.SUCCESS("Ready for ZATCA production."))
