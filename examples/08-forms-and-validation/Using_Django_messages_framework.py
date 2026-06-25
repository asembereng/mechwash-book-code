from django.contrib import messages
from django.shortcuts import redirect

# In a view, after a successful action:
def update_customer(request, pk):
    # ... process the form ...
    messages.success(request, "Customer profile updated.")
    messages.error(request, "Failed to process payment. Please try again.")
    messages.warning(request, "This customer has 3 no-shows on record.")
    messages.info(request, "Appointment reminder sent via SMS.")
    return redirect("customers:detail", pk=customer.pk)
