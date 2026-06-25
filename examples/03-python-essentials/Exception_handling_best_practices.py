import httpx
from django.core.exceptions import ObjectDoesNotExist

# BAD: catches everything, hides real bugs
try:
    vehicle = Vehicle.objects.get(vin=vin)
except:   # never do this
    vehicle = None

# ALSO BAD: too broad
try:
    vehicle = Vehicle.objects.get(vin=vin)
except Exception:   # still too broad
    vehicle = None

# GOOD: catch specific exceptions
try:
    vehicle = Vehicle.objects.get(vin=vin, tenant_id=shop_id)
except Vehicle.DoesNotExist:
    vehicle = None    # expected case: VIN not in our system

# GOOD: multiple except clauses for different error types
def decode_vin_from_api(vin: str) -> dict:
    try:
        response = httpx.get(f"https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVin/{vin}?format=json")
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        raise VinDecodeError("NHTSA API timed out") from None
    except httpx.HTTPStatusError as e:
        raise VinDecodeError(f"NHTSA API returned {e.response.status_code}") from e

# Custom exceptions (define these in your app)
class VinDecodeError(Exception):
    pass

class InsufficientPermissionsError(Exception):
    pass

class PaymentProcessingError(Exception):
    def __init__(self, message: str, stripe_code: str | None = None):
        super().__init__(message)
        self.stripe_code = stripe_code
