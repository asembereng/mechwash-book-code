import factory
from factory.django import DjangoModelFactory
from apps.customers.models import Customer, Vehicle

class CustomerFactory(DjangoModelFactory):
    class Meta:
        model = Customer

    tenant      = factory.SubFactory("apps.tenants.tests.factories.ShopFactory")
    first_name  = factory.Faker("first_name")
    last_name   = factory.Faker("last_name")
    phone       = factory.Sequence(lambda n: f"+1604555{n:04d}")
    phone_normalized = factory.LazyAttribute(lambda o: o.phone)
    email       = factory.Faker("email")
    sms_opt_out = False


class VehicleFactory(DjangoModelFactory):
    class Meta:
        model = Vehicle

    tenant   = factory.SelfAttribute("customer.tenant")
    customer = factory.SubFactory(CustomerFactory)
    year     = 2020
    make     = "Toyota"
    model    = "Corolla"
    color    = "Silver"
