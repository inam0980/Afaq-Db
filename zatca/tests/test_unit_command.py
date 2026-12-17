"""Integration tests: zatca_unit (list, pause, resume) and the go-live checklist."""

import datetime as dt
from io import StringIO

import pytest
from django.core.exceptions import ValidationError
from django.core.management import CommandError, call_command
from django.utils import timezone

from customers.tests.factories import CustomerFactory
from invoicing.tests.factories import issued_invoice
from zatca import services
from zatca.models import EgsUnit
from zatca.tests.fake_zatca import OTP, FakeZatca

pytestmark = pytest.mark.django_db


def run(*args):
    out = StringIO()
    try:
        call_command("zatca_unit", *args, stdout=out)
    except CommandError as exc:
        return out.getvalue(), exc
    return out.getvalue(), None


def unit():
    return EgsUnit.objects.get(production_token__gt="")


def demo_unit():
    """A newer demo unit next to the onboarded one (in use, being the newest)."""
    live_unit = unit()
    return EgsUnit.objects.create(name="AFAQ-EGS-DEMO", environment=EgsUnit.Environment.DEMO,
                                  certificate=live_unit.certificate, private_key=live_unit.private_key)


# --- list / pause / resume -------------------------------------------------------------------

def test_lists_the_units(live):
    EgsUnit.objects.filter(pk=demo_unit().pk).update(is_active=False)
    out, error = run()
    egs = unit()
    assert error is None
    assert f"{egs.pk}  {egs.name}" in out and "Simulation" in out and "onboarded" in out
    assert "IN USE" in out and "paused" in out and "ICV 0" in out


def test_only_the_newest_active_unit_is_in_use(live):
    demo = demo_unit()                                          # both active: the newest one signs
    out, error = run()
    lines = {line.split()[0]: line for line in out.splitlines()}
    assert "IN USE" in lines[str(demo.pk)]
    assert "standby" in lines[str(unit().pk)] and "IN USE" not in lines[str(unit().pk)]


def test_pause_stops_signing_and_sending(live):
    out, error = run("--pause")
    assert error is None and "paused" in out
    assert not EgsUnit.objects.filter(is_active=True).exists()
    with pytest.raises(ValidationError, match="No ZATCA e-invoicing unit"):
        services.generate(issued_invoice(customer=CustomerFactory()))


def test_resume_a_paused_unit(live):
    run("--pause")
    out, error = run("--resume", str(unit().pk))
    assert error is None and "in use" in out
    assert services.active_unit() == unit()


def test_resume_makes_it_the_only_unit_in_use(live):
    demo = demo_unit()
    assert services.active_unit() == demo
    run("--resume", str(unit().pk))
    demo.refresh_from_db()
    assert not demo.is_active and services.active_unit() == unit()


def test_resuming_production_needs_confirmation(live):
    EgsUnit.objects.update(environment=EgsUnit.Environment.PRODUCTION)
    run("--pause")
    out, error = run("--resume", str(unit().pk))
    assert error is not None and "--confirm-production" in str(error)
    assert services.active_unit() is None
    out, error = run("--resume", str(unit().pk), "--confirm-production")
    assert error is None and services.active_unit() == unit()


def test_resume_refuses_a_unit_that_is_not_onboarded(settings):
    settings.ZATCA_API_URLS = {"sandbox": "", "simulation": "https://zatca.example/sim", "production": ""}
    half = services.start_onboarding(environment="simulation", otp=OTP, transport=FakeZatca())
    EgsUnit.objects.update(is_active=False)
    out, error = run("--resume", str(half.pk))
    assert error is not None and "not onboarded" in str(error)
    assert services.active_unit() is None


def test_resume_unknown_unit():
    out, error = run("--resume", "99")
    assert error is not None and "No e-invoicing unit with ID 99" in str(error)


# --- the go-live checklist ---------------------------------------------------------------------

@pytest.fixture
def ready(live, settings):
    EgsUnit.objects.update(environment=EgsUnit.Environment.PRODUCTION)
    settings.ZATCA_API_URLS = {**settings.ZATCA_API_URLS, "production": "https://zatca.example/prod"}
    settings.DEBUG = False
    settings.ZATCA_AUTO_SEND = True
    return settings


def failures(out):
    return [line for line in out.splitlines() if line.startswith("FAIL")]


def test_checklist_passes_when_ready(ready):
    out, error = run("--check")
    assert error is None and failures(out) == []
    assert "Ready for ZATCA production" in out
    assert "OK   Unit" in out and "OK   Seller" in out


def test_checklist_fails_without_a_unit_in_use(ready):
    run("--pause")
    out, error = run("--check")
    assert error is not None
    assert any(f"--resume {unit().pk} --confirm-production" in line for line in failures(out))


def test_checklist_fails_with_a_simulation_unit(live, settings):
    settings.ZATCA_API_URLS = {**settings.ZATCA_API_URLS, "production": "https://zatca.example/prod"}
    out, error = run("--check")
    assert error is not None and any("Simulation" in line for line in failures(out))


def test_checklist_fails_without_the_production_address(ready):
    ready.ZATCA_API_URLS = {**ready.ZATCA_API_URLS, "production": ""}
    out, error = run("--check")
    assert error is not None and any("ZATCA_PRODUCTION_URL" in line for line in failures(out))


@pytest.mark.parametrize("name,value,shown", [
    ("COMPANY_BUILDING_NO", "", "COMPANY_BUILDING_NO"),
    ("COMPANY_BUILDING_NO", "12", "COMPANY_BUILDING_NO"),
    ("COMPANY_POSTAL_CODE", "123", "COMPANY_POSTAL_CODE"),
    ("COMPANY_VAT_NUMBER", "30070651480000", "COMPANY_VAT_NUMBER"),
    ("COMPANY_STREET", "", "COMPANY_STREET"),
    ("COMPANY_NAME", "", "COMPANY_NAME"),
])
def test_checklist_fails_on_incomplete_seller_details(ready, name, value, shown):
    setattr(ready, name, value)
    out, error = run("--check")
    assert error is not None and any(shown in line for line in failures(out))


def test_checklist_fails_when_debug_is_on(ready):
    ready.DEBUG = True
    out, error = run("--check")
    assert error is not None and any("DEBUG" in line for line in failures(out))


def test_checklist_fails_when_auto_send_is_off(ready):
    ready.ZATCA_AUTO_SEND = False
    out, error = run("--check")
    assert error is not None and any("ZATCA_AUTO_SEND" in line for line in failures(out))


def test_checklist_fails_on_an_expired_certificate(ready, monkeypatch):
    monkeypatch.setattr(services, "certificate_expires", lambda egs: timezone.now() - dt.timedelta(days=1))
    out, error = run("--check")
    assert error is not None and any("certificate" in line.lower() for line in failures(out))


def test_checklist_warns_when_the_certificate_expires_soon(ready, monkeypatch):
    monkeypatch.setattr(services, "certificate_expires", lambda egs: timezone.now() + dt.timedelta(days=10))
    out, error = run("--check")
    assert error is None and any(line.startswith("WARN") and "certificate" in line.lower()
                                 for line in out.splitlines())


def test_certificate_expiry_is_read_from_the_certificate(live):
    expires = services.certificate_expires(unit())
    assert timezone.now() + dt.timedelta(days=29) < expires < timezone.now() + dt.timedelta(days=31)


def test_checklist_counts_unsent_invoices_while_paused(ready):
    issued_invoice(customer=CustomerFactory())
    run("--pause")
    out, error = run("--check")
    assert any(line.startswith("WARN") and "1 invoice(s)" in line for line in out.splitlines())


def test_checklist_warns_about_unsent_invoices(ready):
    issued_invoice(customer=CustomerFactory())
    out, error = run("--check")
    assert error is None
    assert any(line.startswith("WARN") and "zatca_send_pending" in line for line in out.splitlines())
