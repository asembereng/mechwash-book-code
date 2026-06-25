# Layer 1: Form validation (user-facing, with friendly error messages)
class BookingForm(forms.Form):
    scheduled_date = forms.DateField()

    def clean_scheduled_date(self):
        date = self.cleaned_data["scheduled_date"]
        if date < timezone.now().date():
            raise ValidationError("Cannot book in the past.")
        if date > timezone.now().date() + timedelta(days=60):
            raise ValidationError("Cannot book more than 60 days in advance.")
        return date

# Layer 2: Service layer (assumes valid input, checks business constraints)
class BookingService:
    @staticmethod
    def create(tenant_id, customer, vehicle, service, scheduled_at, created_by):
        # Check availability (business constraint, not user error)
        if not AvailabilityEngine.is_slot_available(tenant_id, scheduled_at, service):
            raise SlotNotAvailableError("That time slot is no longer available.")

        # Atomic creation
        with transaction.atomic():
            booking = Booking.objects.create(
                tenant_id=tenant_id,
                customer=customer,
                vehicle=vehicle,
                service=service,
                scheduled_at=scheduled_at,
                created_by=created_by,
            )
            work_order = WorkOrder.objects.create(
                booking=booking,
                tenant_id=tenant_id,
            )
        return booking

# Layer 3: Database constraints (last defence)
# In the migration or via Meta.constraints:
models.CheckConstraint(
    check=models.Q(scheduled_at__gte=models.Now()),
    name="chk_bookings_future_date",
)
