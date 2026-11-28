"""Unit tests: the onboarding CSR (Security Features standard §2.2.2, Table 1) matches what ZATCA's SDK builds."""

import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import ExtensionOID

from zatca import csr, signing
from zatca.tests import sdk_vectors as sdk

TEMPLATE_OID = x509.ObjectIdentifier("1.3.6.1.4.1.311.20.2")


@pytest.fixture(scope="module")
def key_pem():
    return signing.generate_private_key("secp256k1")


def load(pem):
    return x509.load_pem_x509_csr(pem.encode("ascii"))


def test_csr_matches_the_sdk_layout_byte_for_byte(key_pem):
    ours = load(csr.build_csr(key_pem, csr.CsrConfig(**sdk.CSR_CONFIG), environment="simulation"))
    theirs = load(sdk.SIMULATION_CSR)
    assert ours.subject.public_bytes() == theirs.subject.public_bytes()
    for oid in (TEMPLATE_OID, ExtensionOID.SUBJECT_ALTERNATIVE_NAME):
        assert ours.extensions.get_extension_for_oid(oid).value.public_bytes() == \
            theirs.extensions.get_extension_for_oid(oid).value.public_bytes()
    assert len(list(ours.extensions)) == len(list(theirs.extensions)) == 2


@pytest.mark.parametrize("environment, template", [
    ("sandbox", b"TSTZATCA-Code-Signing"),
    ("simulation", b"PREZATCA-Code-Signing"),
    ("production", b"ZATCA-Code-Signing"),
])
def test_certificate_template_depends_on_the_environment(key_pem, environment, template):
    request = load(csr.build_csr(key_pem, csr.CsrConfig(**sdk.CSR_CONFIG), environment=environment))
    raw = request.extensions.get_extension_for_oid(TEMPLATE_OID).value.value
    assert raw == bytes([0x0C, len(template)]) + template        # DER UTF8String


def test_unknown_environment_is_refused(key_pem):
    with pytest.raises(ValueError, match="No ZATCA certificate template"):
        csr.build_csr(key_pem, csr.CsrConfig(**sdk.CSR_CONFIG), environment="demo")


def test_csr_is_signed_with_the_egs_key(key_pem):
    request = load(csr.build_csr(key_pem, csr.CsrConfig(**sdk.CSR_CONFIG), environment="sandbox"))
    assert request.is_signature_valid
    assert request.signature_hash_algorithm.name == "sha256"
    public = signing.load_key(key_pem).public_key()
    assert request.public_key().public_numbers() == public.public_numbers()
    public.verify(request.signature, request.tbs_certrequest_bytes, ec.ECDSA(hashes.SHA256()))


@pytest.mark.parametrize("field, value, message", [
    ("organization_identifier", "300000000000004", "15 digits, starting and ending with 3"),
    ("organization_identifier", "30000000000003", "15 digits, starting and ending with 3"),
    ("invoice_type", "11", "4 digits of 0 and 1"),
    ("invoice_type", "1200", "4 digits of 0 and 1"),
    ("serial_number", "AFAQ-1", '"1-...|2-...|3-..."'),
    ("common_name", "", "Common name is required"),
])
def test_config_is_validated(field, value, message):
    values = {**sdk.CSR_CONFIG, field: value}
    with pytest.raises(ValueError, match=message):
        csr.CsrConfig(**values)


def test_vat_group_member_needs_a_10_digit_tin_as_unit():
    group = {**sdk.CSR_CONFIG, "organization_identifier": "399999999910003"}     # 11th digit 1 = VAT group
    with pytest.raises(ValueError, match="10-digit TIN"):
        csr.CsrConfig(**{**group, "organization_unit": "Riyadh Branch"})
    assert csr.CsrConfig(**{**group, "organization_unit": "3999999999"}).organization_unit == "3999999999"
