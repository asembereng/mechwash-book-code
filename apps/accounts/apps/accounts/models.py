import uuid
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.db import models

class UserManager(BaseUserManager):
    """Custom manager because our User uses phone as the identifier."""

    def create_user(self, phone, tenant_id, password=None, **extra_fields):
        if not phone:
            raise ValueError("Phone number is required")
        from core.utils import normalize_phone
        phone = normalize_phone(phone)
        user = self.model(phone=phone, tenant_id=tenant_id, **extra_fields)
        if password:
            user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, password, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        # Superusers don't belong to a tenant
        return self.create_user(phone, tenant_id=None, password=password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """MechWash user. Identified by phone number, not username or email."""

    ROLE_OWNER      = "owner"
    ROLE_MANAGER    = "manager"
    ROLE_FRONT_DESK = "front_desk"
    ROLE_TECHNICIAN = "technician"
    ROLE_CHOICES = [
        (ROLE_OWNER,      "Owner"),
        (ROLE_MANAGER,    "Manager"),
        (ROLE_FRONT_DESK, "Front Desk"),
        (ROLE_TECHNICIAN, "Technician"),
    ]

    id        = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant_id = models.UUIDField(null=True, blank=True, db_index=True)  # null for superusers

    # Identifier field (instead of username)
    phone           = models.CharField(max_length=20, unique=True)
    phone_normalized = models.CharField(max_length=20, unique=True)

    # Profile
    first_name  = models.CharField(max_length=100)
    last_name   = models.CharField(max_length=100, blank=True)
    email       = models.EmailField(blank=True)
    role        = models.CharField(max_length=20, choices=ROLE_CHOICES,
                                   default=ROLE_TECHNICIAN)
    avatar_url  = models.URLField(blank=True)
    pin_hash    = models.CharField(max_length=128, blank=True)  # hashed 4-digit PIN

    # Django required fields
    is_active   = models.BooleanField(default=True)
    is_staff    = models.BooleanField(default=False)  # access to /admin/

    date_joined = models.DateTimeField(auto_now_add=True)
    last_login  = models.DateTimeField(null=True, blank=True)

    objects = UserManager()

    USERNAME_FIELD  = "phone"    # used for login
    REQUIRED_FIELDS = ["first_name"]   # prompted by createsuperuser

    class Meta:
        db_table = "users"
        constraints = [
            models.UniqueConstraint(
                fields=["tenant_id", "phone"],
                name="uq_users_tenant_phone",
            )
        ]

    def __str__(self) -> str:
        return f"{self.first_name} ({self.phone})"

    @property
    def display_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip() or self.phone

    # Role helper properties
    @property
    def is_owner(self) -> bool:
        return self.role == self.ROLE_OWNER

    @property
    def is_manager_or_above(self) -> bool:
        return self.role in (self.ROLE_OWNER, self.ROLE_MANAGER)

    def set_pin(self, pin: str) -> None:
        """Hash and store a 4-digit PIN."""
        from django.contrib.auth.hashers import make_password
        self.pin_hash = make_password(pin)

    def check_pin(self, pin: str) -> bool:
        """Verify a PIN against the stored hash."""
        from django.contrib.auth.hashers import check_password
        return check_password(pin, self.pin_hash)
