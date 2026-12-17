import pytest


@pytest.fixture(autouse=True)
def seller(settings):
    """Seller details as printed on invoices and required by ZATCA (BR-KSA-08/09/37/66)."""
    settings.COMPANY_NAME = "AFAQ ALSIYANAH ALDAWLIYAH EST"
    settings.COMPANY_VAT_NUMBER = "399999999900003"
    settings.COMPANY_CR_NUMBER = "1010101010"
    settings.COMPANY_STREET = "Prince Sultan Road"
    settings.COMPANY_BUILDING_NO = "2322"
    settings.COMPANY_DISTRICT = "Al Murabba"
    settings.COMPANY_CITY = "Riyadh"
    settings.COMPANY_POSTAL_CODE = "12345"
    settings.ZATCA_ZERO_RATE_REASON = "VATEX-SA-33"
    settings.ZATCA_CURVE = "secp256k1"
    settings.ZATCA_ORGANIZATION_NAME = ""             # tests never depend on the local .env
    return settings


@pytest.fixture
def live(settings, monkeypatch):
    """An onboarded unit in use, as after go-live. Every call to ZATCA goes to a fake (returned)."""
    from zatca import api, services
    from zatca.tests.fake_zatca import OTP, FakeZatca

    settings.ZATCA_API_URLS = {"sandbox": "", "simulation": "https://zatca.example/sim", "production": ""}
    settings.ZATCA_LOCATION = "JEMA7983"
    zatca = FakeZatca()
    services.finish_onboarding(services.start_onboarding(environment="simulation", otp=OTP, transport=zatca),
                               transport=zatca)
    zatca.calls.clear()
    monkeypatch.setattr(api, "urllib_transport", zatca)
    return zatca


def offline(*args):
    from zatca import api

    raise api.ZatcaApiError("Could not reach ZATCA: timeout")
