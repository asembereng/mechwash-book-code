# customers/forms.py
from django import forms
from .models import Customer

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "first_name", "last_name", "phone", "email",
            "preferred_language", "marketing_opt_in",
        ]
        widgets = {
            "phone": forms.TextInput(attrs={
                "placeholder": "+1 (416) 555-0100",
                "data-type": "phone",          # for JS formatting
            }),
            "preferred_language": forms.RadioSelect(),
        }
        labels = {
            "marketing_opt_in": "Send me promotional messages",
        }
        help_texts = {
            "phone": "Required. Customers are identified by their phone number.",
        }

    def __init__(self, *args, **kwargs):
        # Accept extra keyword arguments from the view
        self.tenant_id = kwargs.pop("tenant_id", None)
        super().__init__(*args, **kwargs)

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        from core.utils import normalize_phone
        normalized = normalize_phone(phone)

        # Check for duplicate phone within the same shop
        qs = Customer.objects.filter(
            tenant_id=self.tenant_id,
            phone_normalized=normalized,
        )
        if self.instance.pk:   # editing existing customer
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError(
                "A customer with this phone number already exists."
            )
        return normalized
