"""HTTP client for ZATCA's e-invoicing APIs (onboarding, compliance checks, reporting, clearance).

VERIFIED from the official Developer Portal user manual (v3, §2.3.10 and §3):
* Basic authentication: base64("<binarySecurityToken>:<secret>"); API version header V2;
* invoice calls send the invoice hash, the UUID and the base64 of the signed XML;
* onboarding: OTP + CSR -> compliance CSID (+ request ID) -> compliance invoices -> production CSID.

NOT YET VERIFIED (shown only on the logged-in Swagger page): the base URL of each environment, the
paths below and the OTP / clearance header names. They live here and in settings.ZATCA_API_URLS so
they can be corrected in one place; nothing is called until a base URL is configured.
"""

import base64
import json
import urllib.error
import urllib.request
from dataclasses import dataclass, field

PATHS = {
    "compliance_csid": "/compliance",
    "compliance_invoice": "/compliance/invoices",
    "production_csid": "/production/csids",
    "reporting": "/invoices/reporting/single",
    "clearance": "/invoices/clearance/single",
}
OTP_HEADER = "OTP"
CLEARANCE_HEADER = "Clearance-Status"
API_VERSION = "V2"
TIMEOUT = 90                     # ZATCA's compliance checks can take well over 30 seconds


class ZatcaApiError(Exception):
    """The call itself failed (network, authentication, server error) — not a rejected document."""


@dataclass(frozen=True)
class Credentials:
    token: str        # binarySecurityToken (the CSID)
    secret: str

    def header(self) -> str:
        return "Basic " + base64.b64encode(f"{self.token}:{self.secret}".encode("utf-8")).decode("ascii")


@dataclass
class Result:
    status: int
    data: dict = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.status in (200, 202)

    def _messages(self, key):
        return list((self.data.get("validationResults") or {}).get(key) or [])

    @property
    def errors(self) -> list:
        return self._messages("errorMessages")

    @property
    def warnings(self) -> list:
        return self._messages("warningMessages")


def urllib_transport(method, url, headers, body, timeout):
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:     # noqa: S310 (https only)
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        raise ZatcaApiError(f"Could not reach ZATCA: {exc}") from exc


def certificate_pem(token: str) -> str:
    """The binarySecurityToken is the base64 of the certificate's own base64 text."""
    cert_b64 = base64.b64decode(token).decode("ascii").strip()
    return f"-----BEGIN CERTIFICATE-----\n{cert_b64}\n-----END CERTIFICATE-----\n"


class Client:
    def __init__(self, base_url: str, *, transport=urllib_transport, timeout: int = TIMEOUT):
        if not base_url:
            raise ZatcaApiError("The ZATCA API address is not configured for this environment.")
        if not base_url.startswith("https://"):
            raise ZatcaApiError("The ZATCA API address must use https.")
        self.base_url = base_url.rstrip("/")
        self.transport = transport
        self.timeout = timeout

    def _post(self, path, payload, *, credentials=None, extra=None) -> Result:
        headers = {"Accept": "application/json", "Content-Type": "application/json",
                   "Accept-Language": "en", "Accept-Version": API_VERSION, **(extra or {})}
        if credentials:
            headers["Authorization"] = credentials.header()
        status, raw = self.transport("POST", self.base_url + PATHS[path], headers,
                                     json.dumps(payload).encode("utf-8"), self.timeout)
        try:
            data = json.loads(raw) if raw else {}
        except ValueError:
            data = {"raw": raw[:500].decode("utf-8", "replace")}
        if status in (401, 403) or status >= 500:
            raise ZatcaApiError(f"ZATCA answered {status}: {data}")
        return Result(status, data if isinstance(data, dict) else {"data": data})

    @staticmethod
    def _document(invoice_hash, uuid, xml: bytes) -> dict:
        return {"invoiceHash": invoice_hash, "uuid": str(uuid), "invoice": base64.b64encode(xml).decode("ascii")}

    # --- onboarding ---
    def compliance_csid(self, csr_pem: str, otp: str) -> Result:
        csr = base64.b64encode(csr_pem.encode("ascii")).decode("ascii")
        return self._post("compliance_csid", {"csr": csr}, extra={OTP_HEADER: otp})

    def compliance_invoice(self, credentials, *, invoice_hash, uuid, xml) -> Result:
        return self._post("compliance_invoice", self._document(invoice_hash, uuid, xml), credentials=credentials)

    def production_csid(self, credentials, *, compliance_request_id) -> Result:
        return self._post("production_csid", {"compliance_request_id": str(compliance_request_id)},
                          credentials=credentials)

    # --- documents ---
    def report(self, credentials, *, invoice_hash, uuid, xml) -> Result:
        return self._post("reporting", self._document(invoice_hash, uuid, xml), credentials=credentials,
                          extra={CLEARANCE_HEADER: "0"})

    def clear(self, credentials, *, invoice_hash, uuid, xml) -> Result:
        return self._post("clearance", self._document(invoice_hash, uuid, xml), credentials=credentials,
                          extra={CLEARANCE_HEADER: "1"})
