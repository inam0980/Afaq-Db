import factory

from customers.tests.factories import CustomerFactory
from expenses.tests.factories import UserFactory
from jobs.models import Job, ServiceType


def with_service(kwargs):
    """Let tests name a service by its code: service_type="plumbing"."""
    if isinstance(kwargs.get("service_type"), str):
        kwargs["service_type"] = ServiceType.objects.get(code=kwargs["service_type"])
    return kwargs


class JobFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Job

    customer = factory.SubFactory(CustomerFactory)
    service_type = "ac"
    title = "AC not cooling"
    created_by = factory.SubFactory(UserFactory)

    @classmethod
    def _adjust_kwargs(cls, **kwargs):
        return with_service(kwargs)
