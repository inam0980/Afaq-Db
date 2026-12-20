import datetime as dt
from decimal import Decimal

import factory
from django.utils import timezone

from customers.tests.factories import CustomerFactory
from expenses.tests.factories import UserFactory
from invoicing.services import recalculate
from quotations.models import Quotation, QuotationLine


class QuotationFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Quotation

    customer = factory.SubFactory(CustomerFactory)
    title = factory.Sequence(lambda n: f"AC maintenance {n}")
    service_type = "ac"
    issue_date = factory.LazyFunction(timezone.localdate)
    valid_until = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=30))
    created_by = factory.SubFactory(UserFactory)


def quotation_with(*prices, **kwargs):
    quotation = QuotationFactory(**kwargs)
    for i, price in enumerate(prices, 1):
        QuotationLine.objects.create(quotation=quotation, description=f"Item {i}", unit_price=Decimal(price))
    return recalculate(quotation)
