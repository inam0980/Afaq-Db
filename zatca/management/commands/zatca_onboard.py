"""Onboard this server as a ZATCA e-invoicing unit.

    python manage.py zatca_onboard --environment simulation --otp 123456
    python manage.py zatca_onboard --resume 3            # retry the compliance checks, no new OTP

The OTP comes from the Fatoora portal (simulation or production) of the VAT account holder and
expires quickly: run this as soon as it is generated. API addresses: ZATCA_*_URL in .env.
"""

from django.core.management.base import BaseCommand, CommandError

from zatca.models import EgsUnit
from zatca.services import OnboardingError, finish_onboarding, start_onboarding


class Command(BaseCommand):
    help = "Onboard a ZATCA e-invoicing unit with an OTP (compliance CSID, compliance checks, production CSID)."

    def add_arguments(self, parser):
        parser.add_argument("--environment", choices=["sandbox", "simulation", "production"])
        parser.add_argument("--otp", help="One-time password from the Fatoora portal.")
        parser.add_argument("--resume", type=int, metavar="UNIT_ID",
                            help="Retry the compliance checks of a unit that already has a compliance certificate.")
        parser.add_argument("--confirm-production", action="store_true",
                            help="Required for production: real invoices will be signed with this unit.")

    def handle(self, *args, **options):
        egs = None
        try:
            if options["resume"]:
                egs = EgsUnit.objects.filter(pk=options["resume"]).first()
                if egs is None:
                    raise CommandError(f"No e-invoicing unit with ID {options['resume']}.")
            else:
                egs = self._start(options)
            self.stdout.write(f"Running compliance checks for unit {egs.pk} ({egs.get_environment_display()})...")
            egs = finish_onboarding(egs)
        except OnboardingError as exc:
            for message in exc.messages:
                self.stderr.write(message)
            if egs is not None:
                raise CommandError(f"Onboarding stopped. Fix the problem, then run: "
                                   f"python manage.py zatca_onboard --resume {egs.pk}") from exc
            raise CommandError(f"Onboarding failed: {exc}") from exc
        self.stdout.write(self.style.SUCCESS(f"Onboarded: {egs}. New invoices are signed with this unit."))

    def _start(self, options):
        environment, otp = options["environment"], options["otp"]
        if not environment:
            raise CommandError("Give --environment (sandbox, simulation or production) or --resume UNIT_ID.")
        if environment == "production" and not options["confirm_production"]:
            raise CommandError("Production onboarding signs real invoices: add --confirm-production to go ahead.")
        if not otp:
            raise CommandError("Give the OTP from the Fatoora portal with --otp.")
        egs = start_onboarding(environment=environment, otp=otp)
        self.stdout.write(f"Compliance certificate received (unit {egs.pk}).")
        return egs
