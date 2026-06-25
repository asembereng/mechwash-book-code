from django.contrib.auth.backends import BaseBackend

class PinBackend(BaseBackend):
    """Allow authentication with phone + 4-digit PIN."""

    def authenticate(self, request, phone=None, pin=None, **kwargs):
        if phone is None or pin is None:
            return None

        from .models import User
        from core.utils import normalize_phone

        try:
            phone_normalized = normalize_phone(phone)
            user = User.objects.get(phone_normalized=phone_normalized, is_active=True)
        except User.DoesNotExist:
            return None

        if user.pin_hash and user.check_pin(pin):
            return user
        return None

    def get_user(self, user_id):
        from .models import User
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
