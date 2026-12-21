"""Invoice lines: units, discounts, adding and removing lines, the totals, and the printed buyer."""

import json
import shutil
import subprocess
from decimal import Decimal as D
from pathlib import Path

import pytest
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils import timezone

from core.money import money
from customers.models import Customer
from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from expenses.tests.factories import UserFactory
from invoicing.forms import LineForm
from invoicing.models import Invoice, InvoiceLine
from invoicing.services import create_credit_note, create_from_job, issue
from invoicing.tests.factories import InvoiceLineFactory, invoice_with_lines, issued_invoice
from jobs.tests.factories import JobFactory

pytestmark = pytest.mark.django_db

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def clerk(client_with_perms):
    return client_with_perms("view_invoice", "add_invoice", "change_invoice", "issue_invoice")


def url(name, inv):
    return reverse(f"invoicing:{name}", args=[inv.pk])


def line(i, **values):
    row = {"description": f"Item {i}", "unit": "PCS", "quantity": "1", "unit_price": "100", "discount": "0",
           "vat_rate": "15", **values}
    return {f"lines-{i}-{k}": v for k, v in row.items()}


def payload(customer, *lines, initial=0):
    today = timezone.localdate().isoformat()
    out = {"customer": customer.pk, "issue_date": today, "due_date": today, "notes": "",
           "lines-TOTAL_FORMS": str(len(lines)), "lines-INITIAL_FORMS": str(initial),
           "lines-MIN_NUM_FORMS": "1", "lines-MAX_NUM_FORMS": "1000"}
    for row in lines:
        out.update(row)
    return out


# --- units ----------------------------------------------------------------------------------

def test_every_requested_unit_can_be_chosen():
    assert {"LM", "KG", "PCS", "ML", "PKT", "PLT", "BOX"} <= set(InvoiceLine.Unit.values)


def test_pieces_are_the_default_unit():
    assert InvoiceLine().unit == "PCS"


def test_unknown_unit_is_refused():
    assert "unit" in LineForm({"description": "x", "unit": "FOO", "quantity": "1", "unit_price": "1",
                               "vat_rate": "15"}).errors


def test_unit_is_printed(clerk):
    inv = invoice_with_lines()
    inv.lines.update(unit="LM")
    html = clerk.get(url("detail", inv)).content.decode()
    assert "الوحدة" in html and "<td>LM</td>" in html


def test_job_invoices_use_the_service_unit():
    job = JobFactory(quoted_amount=D("650"), status="completed")
    assert create_from_job(job, UserFactory()).lines.get().unit == "SRV"


# --- discount ----------------------------------------------------------------------------------

def test_vat_is_charged_after_the_discount():
    item = InvoiceLineFactory(quantity=D("2"), unit_price=D("500"), discount=D("100"))
    assert (item.gross, item.subtotal, item.vat, item.total) == (D("1000.00"), D("900.00"), D("135.00"), D("1035.00"))


def test_discount_cannot_exceed_the_amount():
    form = LineForm({"description": "x", "unit": "PCS", "quantity": "2", "unit_price": "10", "discount": "20.01",
                     "vat_rate": "15"})
    assert set(form.errors) == {"discount"}


def test_discount_may_equal_the_amount_and_may_be_left_empty():
    base = {"description": "x", "unit": "PCS", "quantity": "2", "unit_price": "10", "vat_rate": "15"}
    assert LineForm({**base, "discount": "20"}).is_valid()
    empty = LineForm({**base, "discount": ""})
    assert empty.is_valid() and empty.cleaned_data["discount"] == 0


def test_negative_discount_is_refused():
    assert "discount" in LineForm({"description": "x", "unit": "PCS", "quantity": "1", "unit_price": "10",
                                   "discount": "-1", "vat_rate": "15"}).errors


def test_issue_checks_the_lines_again(admin_user):
    inv = invoice_with_lines("100", "900")
    InvoiceLine.objects.filter(pk=inv.lines.first().pk).update(discount=D("500"))
    with pytest.raises(ValidationError, match="discount"):
        issue(inv, admin_user)


def test_credit_note_copies_unit_and_discount(admin_user):
    inv = invoice_with_lines()
    item = inv.lines.get()
    item.unit, item.discount = "KG", D("100")
    item.save()
    issue(inv, admin_user)
    note = create_credit_note(inv, admin_user, "Returned")
    copy = note.lines.get()
    assert (copy.unit, copy.discount) == ("KG", D("100"))
    assert note.total == D("1035.00")


def test_printed_totals_show_discount_and_vat_rate(clerk):
    inv = invoice_with_lines()
    item = inv.lines.get()
    item.discount = D("100")
    item.save()
    response = clerk.get(url("detail", inv))
    html = response.content.decode()
    assert "Total before discount" in html and "الخصم" in html
    assert response.context["gross"] == D("1000.00") and response.context["discount"] == D("100.00")
    assert "VAT 15%" in html and response.context["vat_rows"] == [(D("15.00"), D("135.00"))]


def test_no_discount_column_without_a_discount(clerk):
    html = clerk.get(url("detail", invoice_with_lines())).content.decode()
    assert "Total before discount" not in html and "الخصم" not in html
    assert "VAT 15%" in html


def _printed_rows(html):
    table = html.split('<table class="table inv-lines">', 1)[1].split("</table>", 1)[0]
    return table, [[cell.split(">", 1)[1].split("<", 1)[0].strip() for cell in row.split("<td")[1:]]
                   for row in table.split("<tbody>", 1)[1].split("<tr>")[1:]]


def test_each_printed_line_shows_its_amount_before_vat(clerk):
    """The client asked for it: quantity x price less the discount, before VAT is added."""
    inv = invoice_with_lines("1000", "200")
    first = inv.lines.first()
    first.unit, first.quantity, first.discount = "LM", D("2"), D("150")
    first.save()
    head, rows = _printed_rows(clerk.get(url("detail", inv)).content.decode())
    assert "Before VAT" in head and "قبل الضريبة" in head
    assert [row[1:] for row in rows] == [["LM", "2.00", "1000.00", "150.00", "1850.00", "15%", "277.50", "2127.50"],
                                         ["PCS", "1.00", "200.00", "0.00", "200.00", "15%", "30.00", "230.00"]]


def test_amount_before_vat_is_printed_without_a_discount_too(clerk):
    head, rows = _printed_rows(clerk.get(url("detail", invoice_with_lines("1000"))).content.decode())
    assert "Before VAT" in head and "الخصم" not in head
    assert [row[1:] for row in rows] == [["PCS", "1.00", "1000.00", "1000.00", "15%", "150.00", "1150.00"]]


def test_each_vat_rate_is_shown_separately(clerk):
    inv = invoice_with_lines()
    InvoiceLineFactory(invoice=inv, unit_price=D("50"), vat_rate=D("0"))
    assert clerk.get(url("detail", inv)).context["vat_rows"] == [(D("15.00"), D("150.00")), (D("0.00"), D("0.00"))]


# --- the form: add and remove lines ------------------------------------------------------------------

def test_form_has_add_and_remove_buttons_and_a_row_template(clerk):
    html = clerk.get(reverse("invoicing:create")).content.decode()
    assert "data-add-line" in html and "data-remove-line" in html
    assert 'name="lines-__prefix__-description"' in html           # the <template> new rows are cloned from
    assert "js/invoice-lines.js" in html
    for total in ("net", "vat", "total"):
        assert f'data-sum="{total}"' in html


def test_form_shows_each_line_before_vat_while_typing(clerk):
    html = clerk.get(reverse("invoicing:create")).content.decode()
    head = html.split('<table class="table line-table">', 1)[1].split("</thead>", 1)[0]
    assert head.index("Discount (SAR)") < head.index("Before VAT") < head.index("Total incl. VAT")
    row = html.split("<template data-line-template>", 1)[1].split("</template>", 1)[0]
    assert row.index("lines-__prefix__-discount") < row.index("data-line-net") < row.index("data-line-total")
    js = (ROOT / "static/js/invoice-lines.js").read_text(encoding="utf-8")
    assert 'row.querySelector("[data-line-net]").textContent = show(t.net);' in js


def test_many_lines_are_saved_at_once(clerk):
    customer = BusinessCustomerFactory()
    response = clerk.post(reverse("invoicing:create"), payload(customer, *[line(i) for i in range(30)]))
    assert response.status_code == 302
    inv = Invoice.objects.get()
    assert inv.lines.count() == 30 and inv.subtotal == D("3000.00")


def test_line_removed_before_saving_is_ignored_even_if_incomplete(clerk):
    customer = BusinessCustomerFactory()
    removed = line(1, description="", unit_price="", DELETE="on")
    assert clerk.post(reverse("invoicing:create"), payload(customer, line(0), removed)).status_code == 302
    assert [x.description for x in Invoice.objects.get().lines.all()] == ["Item 0"]


def test_saved_line_can_be_changed_and_another_removed(clerk):
    inv = invoice_with_lines("100", "200")
    first, second = inv.lines.all()
    response = clerk.post(url("update", inv), payload(
        inv.customer, line(0, id=first.pk, discount="10"), line(1, id=second.pk, DELETE="on"), initial=2))
    assert response.status_code == 302
    inv.refresh_from_db()
    assert inv.lines.get() == first and inv.subtotal == D("90.00")


def test_an_invoice_keeps_at_least_one_line(clerk):
    response = clerk.post(reverse("invoicing:create"),
                          payload(BusinessCustomerFactory(), line(0, DELETE="on")))
    assert response.status_code == 200 and not Invoice.objects.exists()


def test_zero_vat_stays_selected_when_a_draft_is_edited():
    """A saved 0% line used to show 15% in the dropdown, and saving changed the VAT."""
    for rate in ("0", "15"):
        item = InvoiceLineFactory(vat_rate=D(rate))
        item.refresh_from_db()
        assert f'<option value="{rate}" selected>' in LineForm(instance=item)["vat_rate"].as_widget()


# --- live totals (static/js/invoice-lines.js) must agree with the server ------------------------------------

@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_browser_totals_match_the_server():
    cases = [("1", "1000", "0", "15"), ("3", "33.33", "0", "15"), ("0.5", "0.01", "0", "15"), ("1.15", "1.15", "0.10", "15"),
             ("2.50", "19.99", "4.97", "0"), ("7", "14.29", "", "15"), ("1", "0.10", "0", "15")]
    script = ("const t = require(process.argv[1]); const cases = JSON.parse(process.argv[2]);"
              "console.log(JSON.stringify(cases.map(c => t.lineTotals(...c))));")
    out = subprocess.run(["node", "-e", script, str(ROOT / "static/js/invoice-lines.js"), json.dumps(cases)],
                         capture_output=True, text=True, timeout=30, check=True).stdout
    for (qty, price, discount, rate), got in zip(cases, json.loads(out), strict=True):
        net = money(D(qty) * D(price)) - D(discount or "0")
        vat = money(net * D(rate) / 100)
        assert (got["net"], got["vat"]) == (int(net * 100), int(vat * 100)), (qty, price, discount, rate)


# --- the buyer on the invoice --------------------------------------------------------------------------

def test_invoice_carries_the_arabic_name_first(clerk, admin_user):
    customer = BusinessCustomerFactory(name="Riyadh Towers", name_ar="أبراج الرياض", unified_number="7010101010",
                                       secondary_number="5678")
    inv = invoice_with_lines(customer=customer)
    draft = clerk.get(url("detail", inv)).content.decode()
    issue(inv, admin_user)
    Customer.objects.filter(pk=customer.pk).update(name="New", name_ar="جديد", unified_number="7020202020")
    inv.refresh_from_db()
    assert (inv.buyer_name, inv.buyer_name_en, inv.buyer_unified_number) == (
        "أبراج الرياض", "Riyadh Towers", "7010101010")
    assert inv.buyer_address.endswith("12211-5678")
    issued = clerk.get(url("detail", inv)).content.decode()
    for html in (draft, issued):
        assert "أبراج الرياض" in html and "Riyadh Towers" in html and "7010101010" in html
        assert html.index("أبراج الرياض") < html.index("Riyadh Towers")
    assert "جديد" not in issued and "7020202020" not in issued


def test_customer_without_an_arabic_name_gets_no_new_invoice(admin_user):
    customer = CustomerFactory(name="Old Customer", name_ar="")
    inv = invoice_with_lines(customer=customer)
    with pytest.raises(ValidationError, match="Arabic name"):
        issue(inv, admin_user)
    inv.refresh_from_db()
    assert inv.is_draft and inv.number == ""
    Customer.objects.filter(pk=customer.pk).update(name_ar="عميل قديم")
    inv.customer.refresh_from_db()
    issue(inv, admin_user)


def test_invoices_are_found_by_either_name():
    inv = issued_invoice(customer=CustomerFactory(name="Riyadh Towers", name_ar="أبراج الرياض"))
    issued_invoice(customer=CustomerFactory())
    for query in ("أبراج", "towers"):
        assert list(Invoice.objects.search(query)) == [inv]


def test_statement_shows_an_arabic_only_customer(clerk):
    inv = issued_invoice(customer=CustomerFactory(name="", name_ar="أبراج الرياض"))
    html = clerk.get(reverse("invoicing:statement", args=[inv.customer_id])).content.decode()
    assert "أبراج الرياض" in html


def test_form_offers_the_saved_customer_details(clerk):
    customer = BusinessCustomerFactory(cr_number="1010101010", unified_number="7010101010")
    response = clerk.get(reverse("invoicing:create"))
    values = [value for _, value in response.context["customer_details"][customer.pk]]
    assert values == [customer.name_ar, customer.name, customer.mobile, customer.vat_number, "1010101010",
                      "7010101010", customer.address_line]
    assert 'id="customer-details"' in response.content.decode()


def test_credit_note_form_has_no_customer_box(clerk, admin_user):
    note = create_credit_note(issued_invoice(), admin_user, "Returned")
    response = clerk.get(url("update", note))
    assert response.status_code == 200 and response.context["customer_details"] == {}


def test_jobs_are_found_by_the_arabic_customer_name():
    from jobs.models import Job

    job = JobFactory(customer=CustomerFactory(name="", name_ar="أبراج الرياض"))
    JobFactory()
    assert list(Job.objects.search("أبراج")) == [job]
