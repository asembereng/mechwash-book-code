from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

class CustomerListView(LoginRequiredMixin, ListView):
    """List all customers for the current shop."""
    template_name = "customers/list.html"
    context_object_name = "customers"   # variable name in template
    paginate_by = 25                    # auto-paginates the queryset

    def get_queryset(self):
        """Filter to current tenant; apply search if provided."""
        qs = Customer.objects.for_tenant(
            self.request.user.tenant_id
        ).order_by("first_name")

        query = self.request.GET.get("q")
        if query:
            qs = qs.filter(
                models.Q(first_name__icontains=query) |
                models.Q(last_name__icontains=query) |
                models.Q(phone__contains=query)
            )
        return qs

    def get_context_data(self, **kwargs):
        """Add extra context beyond the queryset."""
        context = super().get_context_data(**kwargs)
        context["search_query"] = self.request.GET.get("q", "")
        context["customer_count"] = self.get_queryset().count()
        return context


class CustomerCreateView(LoginRequiredMixin, CreateView):
    model = Customer
    template_name = "customers/form.html"
    fields = ["first_name", "last_name", "phone", "email", "preferred_language"]
    success_url = reverse_lazy("customers:list")

    def form_valid(self, form):
        """Called when the form is valid. Set tenant_id before saving."""
        form.instance.tenant_id = self.request.user.tenant_id
        form.instance.phone_normalized = normalize_phone(form.instance.phone)
        return super().form_valid(form)
