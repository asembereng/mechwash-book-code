# In Python:
from django.urls import reverse

url = reverse("work_orders:detail", kwargs={"pk": work_order.pk})
# Returns: "/work-orders/550e8400-e29b-41d4-a716-446655440000/"

# Redirect using reverse (inside a view function):
from django.shortcuts import redirect
def some_view(request, pk):
    work_order = get_object_or_404(WorkOrder, pk=pk)
    return redirect("work_orders:detail", pk=work_order.pk)

# In templates:
# {% url 'work_orders:detail' pk=order.pk %}
