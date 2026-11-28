"""Unit tests: the sample documents sent for ZATCA's onboarding compliance checks (no database)."""

from decimal import Decimal as D

import pytest

from zatca import samples, signing
from zatca.constants import FIRST_PIH, NS
from zatca.xml_builder import build_invoice


@pytest.fixture(scope="module")
def keys():
    key = signing.generate_private_key("secp256k1")
    return key, signing.demo_certificate(key, common_name="T", vat_number="399999999900003")


def kinds(docs):
    return [(d.invoice_type, d.kind) for d in docs]


def test_samples_cover_every_document_type_the_unit_declares():
    assert kinds(samples.compliance_samples("1100")) == [
        ("standard", "invoice"), ("standard", "credit"), ("standard", "debit"),
        ("simplified", "invoice"), ("simplified", "credit"), ("simplified", "debit"),
    ]
    assert kinds(samples.compliance_samples("0100")) == [
        ("simplified", "invoice"), ("simplified", "credit"), ("simplified", "debit")]
    assert kinds(samples.compliance_samples("1000")) == [
        ("standard", "invoice"), ("standard", "credit"), ("standard", "debit")]


def test_sample_amounts_add_up():
    doc = samples.compliance_samples("1100")[0]
    assert (doc.subtotal, doc.vat_amount, doc.total) == (D("100.00"), D("15.00"), D("115.00"))
    assert doc.lines.all()[0].total == D("115.00")
    assert not doc.is_draft and doc.number.startswith("SME-")


def test_type_codes_and_references(keys):
    xmls = {}
    for icv, doc in enumerate(samples.compliance_samples("1100"), start=1):
        root = build_invoice(doc, uuid=f"00000000-0000-0000-0000-{icv:012d}", icv=icv, pih=FIRST_PIH)
        xmls[(doc.invoice_type, doc.kind)] = root
        assert signing.verify(signing.sign_invoice(root, *keys, simplified=doc.invoice_type == "simplified").xml,
                              keys[1]) == []
    code = lambda key: xmls[key].findtext(f"{{{NS['cbc']}}}InvoiceTypeCode")
    assert [code(("standard", k)) for k in ("invoice", "credit", "debit")] == ["388", "381", "383"]
    assert xmls[("simplified", "debit")].find(f"{{{NS['cbc']}}}InvoiceTypeCode").get("name") == "0200000"
    for kind in ("credit", "debit"):
        root = xmls[("standard", kind)]
        assert root.xpath("cac:BillingReference/cac:InvoiceDocumentReference/cbc:ID", namespaces=NS)[0].text == "SME-1"
        assert root.xpath("cac:PaymentMeans/cbc:InstructionNote", namespaces=NS)[0].text
    assert not xmls[("standard", "invoice")].xpath("cac:BillingReference", namespaces=NS)


def test_standard_samples_have_a_business_buyer_with_vat_and_address(keys):
    std = samples.compliance_samples("1100")[0]
    root = build_invoice(std, uuid="00000000-0000-0000-0000-000000000001", icv=1, pih=FIRST_PIH)
    buyer = "cac:AccountingCustomerParty/cac:Party/"
    assert root.xpath(buyer + "cac:PartyTaxScheme/cbc:CompanyID", namespaces=NS)[0].text == "399999999800003"
    assert len(root.xpath(buyer + "cac:PostalAddress/cbc:BuildingNumber", namespaces=NS)[0].text) == 4
    simplified = samples.compliance_samples("0100")[0]
    assert simplified.buyer_vat_number == ""


def test_unknown_invoice_type_flags_are_refused():
    with pytest.raises(ValueError, match="neither standard nor simplified"):
        samples.compliance_samples("0011")
