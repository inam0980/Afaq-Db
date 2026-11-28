"""Unit tests: ZATCA API client with a fake transport (no network)."""

import base64
import json

import pytest

from zatca import api


class FakeTransport:
    def __init__(self, *responses):
        self.responses = list(responses)
        self.calls = []

    def __call__(self, method, url, headers, body, timeout):
        self.calls.append({"method": method, "url": url, "headers": headers,
                           "body": json.loads(body) if body else None, "timeout": timeout})
        status, data = self.responses.pop(0)
        return status, json.dumps(data).encode() if data is not None else b""


def client(*responses):
    fake = FakeTransport(*responses)
    return api.Client("https://zatca.example/e-invoicing/test", transport=fake), fake


def basic(user, secret):
    return "Basic " + base64.b64encode(f"{user}:{secret}".encode()).decode()


def test_compliance_csid_sends_otp_and_base64_csr():
    c, fake = client((200, {"requestID": 1234, "binarySecurityToken": "VE9LRU4=", "secret": "s3cr3t",
                            "dispositionMessage": "ISSUED"}))
    result = c.compliance_csid("-----BEGIN CERTIFICATE REQUEST-----\nABC\n-----END CERTIFICATE REQUEST-----\n", "123345")
    call = fake.calls[0]
    assert call["method"] == "POST"
    assert call["url"] == "https://zatca.example/e-invoicing/test" + api.PATHS["compliance_csid"]
    assert call["headers"][api.OTP_HEADER] == "123345"
    assert call["headers"]["Accept-Version"] == "V2"
    assert "Authorization" not in call["headers"]
    assert base64.b64decode(call["body"]["csr"]).startswith(b"-----BEGIN CERTIFICATE REQUEST-----")
    assert result.ok and result.data["requestID"] == 1234


def test_invoice_calls_use_basic_auth_and_send_hash_uuid_and_base64_xml():
    c, fake = client((200, {"reportingStatus": "REPORTED"}))
    creds = api.Credentials(token="VE9LRU4=", secret="s3cr3t")
    result = c.report(creds, invoice_hash="aGFzaA==", uuid="3cf5ee18-ee25-44ea-a444-2c37ba7f28be",
                      xml=b"<Invoice/>")
    call = fake.calls[0]
    assert call["url"].endswith(api.PATHS["reporting"])
    assert call["headers"]["Authorization"] == basic("VE9LRU4=", "s3cr3t")
    assert call["headers"]["Accept-Version"] == "V2"
    assert call["body"] == {"invoiceHash": "aGFzaA==", "uuid": "3cf5ee18-ee25-44ea-a444-2c37ba7f28be",
                            "invoice": base64.b64encode(b"<Invoice/>").decode()}
    assert result.ok and result.data["reportingStatus"] == "REPORTED"


def test_clearance_and_compliance_invoice_and_production_csid_paths():
    creds = api.Credentials(token="T", secret="S")
    c, fake = client((200, {"clearanceStatus": "CLEARED"}), (200, {}), (200, {"requestID": 9}))
    c.clear(creds, invoice_hash="h", uuid="u", xml=b"<x/>")
    c.compliance_invoice(creds, invoice_hash="h", uuid="u", xml=b"<x/>")
    c.production_csid(creds, compliance_request_id="1234")
    assert [call["url"].rsplit("test", 1)[1] for call in fake.calls] == [
        api.PATHS["clearance"], api.PATHS["compliance_invoice"], api.PATHS["production_csid"]]
    assert fake.calls[0]["headers"][api.CLEARANCE_HEADER] == "1"
    assert fake.calls[2]["body"] == {"compliance_request_id": "1234"}


def test_rejected_document_is_a_result_not_an_exception():
    errors = {"validationResults": {"status": "ERROR", "errorMessages": [{"code": "BR-KSA-09", "message": "x"}]}}
    c, _fake = client((400, errors))
    result = c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>")
    assert (result.ok, result.status) == (False, 400)
    assert result.errors == [{"code": "BR-KSA-09", "message": "x"}]


def test_accepted_with_warnings_is_ok():
    c, _fake = client((202, {"validationResults": {"warningMessages": [{"code": "W", "message": "w"}]}}))
    result = c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>")
    assert result.ok and result.warnings == [{"code": "W", "message": "w"}] and result.errors == []


@pytest.mark.parametrize("status", [401, 403, 500, 503])
def test_auth_and_server_failures_raise(status):
    c, _fake = client((status, {"message": "nope"}))
    with pytest.raises(api.ZatcaApiError, match=str(status)):
        c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>")


def test_empty_or_non_json_body_is_handled():
    fake = FakeTransport()
    fake.responses = [(200, None)]
    c = api.Client("https://zatca.example", transport=fake)
    assert c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>").data == {}

    def html_transport(method, url, headers, body, timeout):
        return 502, b"<html>Bad gateway</html>"
    with pytest.raises(api.ZatcaApiError, match="502"):
        api.Client("https://zatca.example", transport=html_transport).report(
            api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>")


def test_client_refuses_an_unconfigured_base_url():
    with pytest.raises(api.ZatcaApiError, match="not configured"):
        api.Client("")
    with pytest.raises(api.ZatcaApiError, match="https"):
        api.Client("http://zatca.example")


def test_certificate_from_token():
    cert_b64 = "MIIBdummy"
    token = base64.b64encode(cert_b64.encode()).decode()
    pem = api.certificate_pem(token)
    assert pem == "-----BEGIN CERTIFICATE-----\nMIIBdummy\n-----END CERTIFICATE-----\n"


# --- default transport (urllib), network faked --------------------------------------

class FakeResponse:
    status = 200

    def __init__(self, body):
        self.body = body

    def read(self):
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_urllib_transport_success_http_error_and_network_failure(monkeypatch):
    import io
    import urllib.error
    import urllib.request

    seen = {}

    def ok(request, timeout):
        seen.update(url=request.full_url, method=request.get_method(), timeout=timeout,
                    version=request.get_header("Accept-version"))
        return FakeResponse(b'{"reportingStatus": "REPORTED"}')

    monkeypatch.setattr(urllib.request, "urlopen", ok)
    c = api.Client("https://zatca.example/x", timeout=7)
    assert c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>").data == {
        "reportingStatus": "REPORTED"}
    assert seen == {"url": "https://zatca.example/x" + api.PATHS["reporting"], "method": "POST",
                    "timeout": 7, "version": "V2"}

    def rejected(request, timeout):
        raise urllib.error.HTTPError(request.full_url, 400, "Bad Request", {}, io.BytesIO(b'{"validationResults": {}}'))

    monkeypatch.setattr(urllib.request, "urlopen", rejected)
    assert c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>").status == 400

    def offline(request, timeout):
        raise urllib.error.URLError("no route")

    monkeypatch.setattr(urllib.request, "urlopen", offline)
    with pytest.raises(api.ZatcaApiError, match="Could not reach ZATCA"):
        c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>")


def test_non_object_json_is_wrapped():
    c, _fake = client((200, ["a"]))
    assert c.report(api.Credentials("T", "S"), invoice_hash="h", uuid="u", xml=b"<x/>").data == {"data": ["a"]}
