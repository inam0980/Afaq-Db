"""Onboarding Certificate Signing Request (Security Features Implementation Standards §2.2.2, Table 1).

Layout checked byte-for-byte against the CSR that ZATCA's SDK generates (tests/test_csr.py):
* subject: C, OU (branch, or the member's 10-digit TIN in a VAT group), O, CN;
* extension 1.3.6.1.4.1.311.20.2 (certificate template name, a UTF8String) per environment;
* subjectAltName with one directory name: SN = "1-...|2-...|3-...", UID = VAT number,
  title = invoice types ("TSCZ" flags, e.g. 1100), registeredAddress, businessCategory (industry).
"""

import re
from dataclasses import dataclass

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.x509.oid import NameOID

from zatca.signing import load_key

TEMPLATES = {
    "sandbox": "TSTZATCA-Code-Signing",        # developer portal (fatoora -nonprod)
    "simulation": "PREZATCA-Code-Signing",     # Fatoora simulation (fatoora -sim)
    "production": "ZATCA-Code-Signing",
}
TEMPLATE_OID = x509.ObjectIdentifier("1.3.6.1.4.1.311.20.2")
REGISTERED_ADDRESS = x509.ObjectIdentifier("2.5.4.26")
VAT_NUMBER = re.compile(r"3\d{13}3")
SERIAL = re.compile(r"1-[^|]+\|2-[^|]+\|3-[^|]+")


@dataclass(frozen=True)
class CsrConfig:
    common_name: str
    serial_number: str
    organization_identifier: str
    organization_unit: str
    organization_name: str
    invoice_type: str
    location: str
    industry: str
    country: str = "SA"

    def __post_init__(self):
        if not self.common_name.strip():
            raise ValueError("Common name is required.")
        if not VAT_NUMBER.fullmatch(self.organization_identifier):
            raise ValueError("Organization identifier must be the VAT number: 15 digits, starting and ending with 3.")
        if not SERIAL.fullmatch(self.serial_number):
            raise ValueError('Serial number must look like "1-...|2-...|3-..." (provider|model|serial).')
        if not re.fullmatch(r"[01]{4}", self.invoice_type):
            raise ValueError("Invoice type must be 4 digits of 0 and 1 (TSCZ), e.g. 1100.")
        if self.is_vat_group and not re.fullmatch(r"\d{10}", self.organization_unit):
            raise ValueError("In a VAT group the organization unit must be the member's 10-digit TIN.")

    @property
    def is_vat_group(self) -> bool:
        return self.organization_identifier[10] == "1"


def _template_extension(environment: str) -> x509.UnrecognizedExtension:
    if environment not in TEMPLATES:
        raise ValueError(f"No ZATCA certificate template for environment {environment!r}.")
    name = TEMPLATES[environment].encode("utf-8")
    return x509.UnrecognizedExtension(TEMPLATE_OID, bytes([0x0C, len(name)]) + name)


def build_csr(key_pem: str, config: CsrConfig, *, environment: str) -> str:
    template = _template_extension(environment)
    subject = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, config.country),
        x509.NameAttribute(NameOID.ORGANIZATIONAL_UNIT_NAME, config.organization_unit),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, config.organization_name),
        x509.NameAttribute(NameOID.COMMON_NAME, config.common_name),
    ])
    details = x509.Name([
        x509.NameAttribute(NameOID.SURNAME, config.serial_number),
        x509.NameAttribute(NameOID.USER_ID, config.organization_identifier),
        x509.NameAttribute(NameOID.TITLE, config.invoice_type),
        x509.NameAttribute(REGISTERED_ADDRESS, config.location),
        x509.NameAttribute(NameOID.BUSINESS_CATEGORY, config.industry),
    ])
    request = (
        x509.CertificateSigningRequestBuilder()
        .subject_name(subject)
        .add_extension(template, critical=False)
        .add_extension(x509.SubjectAlternativeName([x509.DirectoryName(details)]), critical=False)
        .sign(load_key(key_pem), hashes.SHA256())
    )
    return request.public_bytes(serialization.Encoding.PEM).decode("ascii")
