# core/models.py
from django.db import models

class TenantQuerySet(models.QuerySet):
    """QuerySet that automatically filters by the current tenant."""

    def for_tenant(self, tenant_id):
        return self.filter(tenant_id=tenant_id, deleted_at__isnull=True)

    def active(self):
        """Exclude soft-deleted records."""
        return self.filter(deleted_at__isnull=True)


class TenantManager(models.Manager):
    def get_queryset(self):
        return TenantQuerySet(self.model, using=self._db)

    def for_tenant(self, tenant_id):
        return self.get_queryset().for_tenant(tenant_id)


class BaseModel(models.Model):
    """Abstract base model for all tenant-scoped models."""
    id        = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.UUIDField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    objects = TenantManager()

    class Meta:
        abstract = True   # Not a real table; subclasses get their own tables

    def soft_delete(self):
        """Mark as deleted without removing from database."""
        from django.utils import timezone
        self.deleted_at = timezone.now()
        self.save(update_fields=["deleted_at"])


# Usage:
# Customer inherits from BaseModel:
class Customer(BaseModel):
    first_name = models.CharField(max_length=100)
    # ...

# Now you can:
Customer.objects.for_tenant(shop_id)              # auto-filtered
Customer.objects.filter(tenant_id=shop_id).active()  # explicit
