# apps/services/utils.py

def total_duration_minutes(service_ids: list, package_ids: list = None) -> int:
    """
    Calculate the total time a booking will take, including buffer times.
    Used by the availability engine (see Chapter~15).
    """
    from .models import Service, Package

    total = 0
    for service in Service.objects.filter(pk__in=service_ids):
        total += service.duration_minutes + service.buffer_minutes

    for package in Package.objects.filter(pk__in=(package_ids or [])):
        total += package.duration_minutes

    return total
