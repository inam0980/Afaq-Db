from decimal import Decimal

import factory
from django.utils import timezone

from customers.tests.factories import CustomerFactory
from expenses.tests.factories import UserFactory
from service_contracts import services
from service_contracts.models import ContractPayment, ServiceContract
from service_contracts.periods import spread


class ServiceContractFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = ServiceContract

    customer = factory.SubFactory(CustomerFactory)
    title = factory.Sequence(lambda n: f"AC maintenance {n}")
    service_type = "ac"
    start_date = factory.LazyFunction(timezone.localdate)
    total = Decimal("500.00")
    created_by = factory.SubFactory(UserFactory)


def contract_with(visits=0, payments=(), **kwargs):
    """A saved contract with evenly spread visits and the given payment amounts."""
    if payments:
        kwargs["total"] = sum(Decimal(p) for p in payments)
    contract = ServiceContractFactory(**kwargs)
    services.plan_visits(contract, visits)
    for due, amount in zip(spread(contract.start_date, contract.duration_months, len(payments)), payments, strict=True):
        ContractPayment.objects.create(contract=contract, due_date=due, amount=Decimal(amount))
    return contract
