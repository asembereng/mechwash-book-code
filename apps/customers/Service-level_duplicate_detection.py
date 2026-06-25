# apps/customers/services.py

class CustomerService:
    @staticmethod
    def find_or_create(tenant_id, phone: str, first_name: str = "",
                       last_name: str = "", **kwargs) -> tuple["Customer", bool]:
        """
        Find an existing customer by phone, or create a new one.
        Returns (customer, created) tuple.
        Raises ValueError for invalid phone numbers.
        """
        from core.utils import normalize_phone
        phone_normalized = normalize_phone(phone)

        # Try exact phone match first (most reliable)
        existing = Customer.objects.for_tenant(tenant_id).filter(
            phone_normalized=phone_normalized
        ).first()

        if existing:
            return existing, False

        # Create new customer
        customer = Customer.objects.create(
            tenant_id=tenant_id,
            phone=phone,
            phone_normalized=phone_normalized,
            first_name=first_name,
            last_name=last_name,
            **kwargs,
        )
        return customer, True
