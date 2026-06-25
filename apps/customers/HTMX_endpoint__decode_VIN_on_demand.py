# apps/customers/htmx_views.py
from django.http import HttpResponse
from django.views.decorators.http import require_POST
from .services import decode_vin

@require_POST
def vin_decode(request):
    """
    Called by HTMX when user leaves the VIN field.
    Returns an HTML fragment with decoded vehicle data.
    """
    vin = request.POST.get("vin", "").strip()

    try:
        data = decode_vin(vin)
        # Return a fragment that HTMX swaps into the form
        return HttpResponse(f"""
            <div hx-swap-oob="true" id="field-year">
              <input type="number" name="year" value="{data['year']}"
                     class="input-field" />
            </div>
            <div hx-swap-oob="true" id="field-make">
              <input type="text" name="make" value="{data['make']}"
                     class="input-field" />
            </div>
            <div hx-swap-oob="true" id="field-model">
              <input type="text" name="model" value="{data['model']}"
                     class="input-field" />
            </div>
        """)
    except ValueError as e:
        return HttpResponse(f'<p class="text-red-600 text-sm">{e}</p>',
                            status=422)
