import datetime as dt
from decimal import Decimal

import factory
from django.utils import timezone

from customers.tests.factories import CustomerFactory
from expenses.tests.factories import UserFactory
from invoicing.services import recalculate
from jobs.tests.factories import with_service
from quotations.models import Quotation, QuotationLine, QuotationService


class QuotationFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Quotation

    customer = factory.SubFactory(CustomerFactory)
    title = factory.Sequence(lambda n: f"AC maintenance {n}")
    service_type = "ac"
    issue_date = factory.LazyFunction(timezone.localdate)
    valid_until = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=30))
    created_by = factory.SubFactory(UserFactory)

    @classmethod
    def _adjust_kwargs(cls, **kwargs):
        return with_service(kwargs)


def quotation_with(*prices, **kwargs):
    quotation = QuotationFactory(**kwargs)
    for i, price in enumerate(prices, 1):
        QuotationLine.objects.create(quotation=quotation, description=f"Item {i}", unit_price=Decimal(price))
    return recalculate(quotation)


def contract_quotation(services_rows=(("plumbing", dt.date(2027, 2, 1), 4),), price="12000", duration_months=12,
                       **kwargs):
    """A quotation for a service contract (12 months unless told) with one priced line."""
    quotation = QuotationFactory(kind=Quotation.Kind.CONTRACT, service_type=None, duration_months=duration_months,
                                 **kwargs)
    QuotationLine.objects.create(quotation=quotation, description="Annual maintenance", unit="SRV",
                                 unit_price=Decimal(price))
    for service_type, first, visits in services_rows:
        QuotationService.objects.create(quotation=quotation, service_type_id=service_type, start_date=first,
                                        visits=visits)
    return recalculate(quotation)
