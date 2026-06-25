python manage.py shell

>>> from customers.models import Customer
>>> Customer.objects.count()
42
>>> c = Customer.objects.first()
>>> print(c.display_name)
John Doe
>>> c.bookings.all()
<QuerySet [<Booking: Booking object (uuid...)>]>
