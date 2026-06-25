# bookings/views.py
from django.http import HttpRequest, HttpResponse

def booking_list(request: HttpRequest) -> HttpResponse:
    """List all bookings for the current shop."""
    return HttpResponse("<h1>Bookings</h1><p>Coming soon.</p>")
