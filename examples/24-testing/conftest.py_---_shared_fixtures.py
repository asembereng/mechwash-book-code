# conftest.py (root)
import pytest

@pytest.fixture
def shop(db):
    from apps.tenants.tests.factories import ShopFactory
    return ShopFactory()

@pytest.fixture
def owner(shop, db):
    from apps.accounts.tests.factories import UserFactory
    return UserFactory(tenant=shop, role="owner")

@pytest.fixture
def customer(shop, db):
    from apps.customers.tests.factories import CustomerFactory
    return CustomerFactory(tenant=shop)

@pytest.fixture
def vehicle(customer, db):
    from apps.customers.tests.factories import VehicleFactory
    return VehicleFactory(customer=customer, tenant=customer.tenant)
