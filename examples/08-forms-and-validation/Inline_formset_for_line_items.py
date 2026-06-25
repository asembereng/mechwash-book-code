# work_orders/forms.py
from django.forms import inlineformset_factory
from .models import WorkOrder, WorkOrderLineItem

# Create a formset factory for line items within a work order
WorkOrderLineItemFormSet = inlineformset_factory(
    parent_model=WorkOrder,
    model=WorkOrderLineItem,
    fields=["service", "description", "quantity", "unit_price"],
    extra=3,        # show 3 empty forms for adding new items
    can_delete=True, # show a checkbox to remove existing items
)

# In the view:
def edit_line_items(request, pk):
    order = get_object_or_404(WorkOrder, pk=pk, tenant_id=request.user.tenant_id)

    if request.method == "POST":
        formset = WorkOrderLineItemFormSet(request.POST, instance=order)
        if formset.is_valid():
            formset.save()
            # Recalculate totals
            WorkOrderService.recalculate_total(order)
            return redirect("work_orders:detail", pk=order.pk)
    else:
        formset = WorkOrderLineItemFormSet(instance=order)

    return render(request, "work_orders/line_items.html", {
        "order": order, "formset": formset
    })
