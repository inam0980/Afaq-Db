"""A fake ZATCA backend for tests: speaks the API contract of zatca.api over an in-memory transport.

It issues real X.509 certificates (from a throw-away CA) for the key in the submitted CSR, so the
documents our code signs with them verify exactly as they would against ZATCA's certificates.
"""

import base64
import datetime as dt
import json

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID
from lxml import etree

from zatca import api
from zatca.constants import NS

OTP = "123345"
CA_KEY = ec.generate_private_key(ec.SECP256K1())
CA_NAME = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "FAKE-ZATCA-CA")])


def issue_certificate(public_key, subject) -> str:
    now = dt.datetime.now(dt.UTC)
    cert = (x509.CertificateBuilder().subject_name(subject).issuer_name(CA_NAME).public_key(public_key)
            .serial_number(x509.random_serial_number()).not_valid_before(now - dt.timedelta(minutes=1))
            .not_valid_after(now + dt.timedelta(days=30)).sign(CA_KEY, hashes.SHA256()))
    cert_b64 = base64.b64encode(cert.public_bytes(serialization.Encoding.DER)).decode()
    return base64.b64encode(cert_b64.encode()).decode()          # binarySecurityToken


class FakeZatca:
    def __init__(self, *, fail=()):
        self.fail = set(fail)          # e.g. {"compliance_csid", "compliance_invoice", "reporting", ...}
        self.calls = []
        self.csr = None
        self.tokens = {}               # token -> secret

    def path_name(self, url):
        return next(name for name, path in sorted(api.PATHS.items(), key=lambda kv: -len(kv[1]))
                    if url.endswith(path))

    def _auth(self, headers):
        user, _, secret = base64.b64decode(headers["Authorization"].split()[1]).decode().partition(":")
        return self.tokens.get(user) == secret

    def __call__(self, method, url, headers, body, timeout):
        name = self.path_name(url)
        payload = json.loads(body)
        self.calls.append({"name": name, "headers": headers, "body": payload})
        if name in self.fail:
            return 400, json.dumps({"validationResults": {"status": "ERROR", "errorMessages": [
                {"code": "FAKE-1", "message": f"{name} rejected by the fake"}]}}).encode()
        if name != "compliance_csid" and not self._auth(headers):
            return 401, b'{"message": "Unauthorized"}'
        handler = getattr(self, name)
        status, data = handler(headers, payload)
        return status, json.dumps(data).encode()

    def compliance_csid(self, headers, payload):
        if headers.get(api.OTP_HEADER) != OTP:
            return 400, {"errors": ["Invalid OTP"]}
        self.csr = x509.load_pem_x509_csr(base64.b64decode(payload["csr"]))
        token = issue_certificate(self.csr.public_key(), self.csr.subject)
        self.tokens[token] = "compliance-secret"
        return 200, {"requestID": 1234567890123, "dispositionMessage": "ISSUED",
                     "binarySecurityToken": token, "secret": "compliance-secret"}

    def compliance_invoice(self, headers, payload):
        root = etree.fromstring(base64.b64decode(payload["invoice"]))
        simplified = root.find(f"{{{NS['cbc']}}}InvoiceTypeCode").get("name").startswith("02")
        key = "reportingStatus" if simplified else "clearanceStatus"
        return 200, {"validationResults": {"status": "PASS"}, key: "REPORTED" if simplified else "CLEARED"}

    def production_csid(self, headers, payload):
        assert payload == {"compliance_request_id": "1234567890123"}
        token = issue_certificate(self.csr.public_key(), self.csr.subject)
        self.tokens[token] = "production-secret"
        return 200, {"requestID": 30368, "binarySecurityToken": token, "secret": "production-secret"}

    def reporting(self, headers, payload):
        return 202, {"reportingStatus": "REPORTED",
                     "validationResults": {"status": "WARNING", "warningMessages": [
                         {"code": "BR-KSA-98", "message": "Submit within 24 hours"}]}}

    def clearance(self, headers, payload):
        if "clearance_disabled" in self.fail:
            return 303, {"message": "Clearance is deactivated, please use the reporting API"}
        xml = base64.b64decode(payload["invoice"]).replace(b"</Invoice>", b"<!-- stamped by ZATCA --></Invoice>")
        return 200, {"clearanceStatus": "CLEARED", "clearedInvoice": base64.b64encode(xml).decode(),
                     "validationResults": {"status": "PASS"}}
