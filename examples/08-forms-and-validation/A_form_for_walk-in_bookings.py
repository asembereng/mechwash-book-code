# bookings/forms.py
from django import forms
from django.core.exceptions import ValidationError
from customers.models import Customer
from .models import Booking

class WalkInBookingForm(forms.Form):
    """Form for staff to create a walk-in booking."""

    customer_phone = forms.CharField(
        max_length=20,
        label="Customer Phone Number",
        widget=forms.TextInput(attrs={
            "placeholder": "+1 (416) 555-0100",
            "class": "input-field",     # CSS class for styling
            "autofocus": True,
        })
    )

    first_name = forms.CharField(max_length=100, required=False)
    last_name  = forms.CharField(max_length=100, required=False)

    service_id = forms.UUIDField(label="Service")

    notes = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 3}),
        required=False,
    )

    def clean_customer_phone(self):
        """
        Called by Django when validating the customer_phone field.
        Convention: clean_<fieldname>() for per-field validation.
        Must return the cleaned/normalised value.
        """
        phone = self.cleaned_data["customer_phone"]
        from core.utils import normalize_phone
        try:
            normalized = normalize_phone(phone)
        except ValueError:
            raise ValidationError(
                "Please enter a valid North American phone number."
            )
        return normalized

    def clean(self):
        """
        Called after all individual field validations pass.
        Use for cross-field validation.
        """
        cleaned_data = super().clean()
        phone = cleaned_data.get("customer_phone")
        first_name = cleaned_data.get("first_name")

        # If the customer doesn't exist yet, we need a name
        if phone and not Customer.objects.filter(phone_normalized=phone).exists():
            if not first_name:
                self.add_error("first_name",
                    "Please enter the customer's first name (new customer).")

        return cleaned_data
