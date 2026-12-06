import datetime as dt
from decimal import Decimal

import factory
from django.contrib.auth import get_user_model
from django.utils import timezone

from contracts.models import Contract


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = get_user_model()

    username = factory.Sequence(lambda n: f"contract_user{n}")


class ContractFactory(factory.django.DjangoModelFactory):
    """A draft for a candidate who is not in the employee list yet."""

    class Meta:
        model = Contract

    name_en = "Test Candidate"
    name_ar = "مرشح تجريبي"
    nationality = "IN"
    id_number = factory.Sequence(lambda n: f"27{n:08d}")
    id_expiry = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=900))
    date_of_birth = dt.date(1995, 5, 5)
    position_en = "AC Technician"
    position_ar = "فني تكييف"
    start_date = factory.LazyFunction(timezone.localdate)
    end_date = factory.LazyFunction(lambda: timezone.localdate() + dt.timedelta(days=729))
    basic = Decimal("2000")
    transport = Decimal("300")
    housing = Decimal("500")
    created_by = factory.SubFactory(UserFactory)
