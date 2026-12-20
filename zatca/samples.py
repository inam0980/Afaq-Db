"""Sample documents for ZATCA's onboarding compliance checks.

Before issuing a production CSID ZATCA checks one document of each type the unit
declared in its CSR (invoice, credit note and debit note — standard "T" and/or
simplified "S"). These samples are built in memory and never saved: they carry
the company's real seller details (from settings) and a fixed test buyer.
"""

import datetime as dt
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from types import SimpleNamespace

from django.utils import timezone

from invoicing.models import Invoice

CENT = Decimal("0.01")
REASON = "Price adjustment agreed with the customer | تعديل السعر المتفق عليه مع العميل"
BUYER_ADDRESS = SimpleNamespace(street="Prince Sultan | الامير سلطان", building_number="2322",
                                district="Al-Murabba | المربع", city="Riyadh | الرياض", postal_code="23333",
                                secondary_number="")


class _Lines(list):
    def all(self):
        return self


@dataclass
class SampleLine:
    description: str
    quantity: Decimal
    unit_price: Decimal
    vat_rate: Decimal = Decimal("15")
    unit: str = "PCS"
    discount: Decimal = Decimal("0")

    @property
    def subtotal(self) -> Decimal:
        return (self.quantity * self.unit_price).quantize(CENT, ROUND_HALF_UP)

    @property
    def vat(self) -> Decimal:
        return (self.subtotal * self.vat_rate / 100).quantize(CENT, ROUND_HALF_UP)

    @property
    def total(self) -> Decimal:
        return self.subtotal + self.vat


@dataclass
class SampleInvoice:
    number: str
    invoice_type: str
    kind: str                                  # invoice / credit / debit
    buyer_name: str
    buyer_vat_number: str
    lines: _Lines
    issued_at: dt.datetime = field(default_factory=timezone.now)
    reason: str = ""
    original: object = None
    customer: object = field(default_factory=lambda: BUYER_ADDRESS)
    is_draft: bool = False
    buyer_cr_number: str = ""                  # samples identify the buyer by VAT number only
    buyer_unified_number: str = ""
    Type = Invoice.Type

    @property
    def issue_date(self) -> dt.date:
        return timezone.localdate(self.issued_at)

    @property
    def is_credit_note(self) -> bool:
        return self.kind == "credit"

    @property
    def is_debit_note(self) -> bool:
        return self.kind == "debit"

    @property
    def subtotal(self) -> Decimal:
        return sum((line.subtotal for line in self.lines), Decimal("0.00"))

    @property
    def vat_amount(self) -> Decimal:
        return sum((line.vat for line in self.lines), Decimal("0.00"))

    @property
    def total(self) -> Decimal:
        return self.subtotal + self.vat_amount


def _documents(invoice_type: str, first_number: int) -> list[SampleInvoice]:
    standard = invoice_type == Invoice.Type.STANDARD
    buyer = dict(buyer_name="Test Buyer Company LLC" if standard else "Walk-in customer",
                 buyer_vat_number="399999999800003" if standard else "")
    original = SimpleNamespace(number=f"SME-{first_number}")
    docs = []
    for offset, kind in enumerate(("invoice", "credit", "debit")):
        docs.append(SampleInvoice(
            number=f"SME-{first_number + offset}", invoice_type=invoice_type, kind=kind,
            lines=_Lines([SampleLine("AC maintenance visit | زيارة صيانة مكيفات", Decimal("1"), Decimal("100.00"))]),
            reason="" if kind == "invoice" else REASON, original=None if kind == "invoice" else original, **buyer))
    return docs


def compliance_samples(invoice_type_flags: str) -> list[SampleInvoice]:
    """`invoice_type_flags` is the CSR's TSCZ map, e.g. "1100" = standard and simplified."""
    docs = []
    if invoice_type_flags[0] == "1":
        docs += _documents(Invoice.Type.STANDARD, 1)
    if invoice_type_flags[1] == "1":
        docs += _documents(Invoice.Type.SIMPLIFIED, 4)
    if not docs:
        raise ValueError("The unit issues neither standard nor simplified invoices.")
    return docs
