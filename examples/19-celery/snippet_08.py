# BAD: running twice sends two emails
def send_reminder(booking_id):
    booking = Booking.objects.get(pk=booking_id)
    send_sms(booking.customer.phone_normalized, "Reminder!")
