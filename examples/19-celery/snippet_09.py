# GOOD: check the flag before sending
def send_reminder(booking_id):
    booking = Booking.objects.get(pk=booking_id)
    if booking.reminder_24h_sent:
        return   # already done
    send_sms(booking.customer.phone_normalized, "Reminder!")
    Booking.objects.filter(pk=booking_id).update(reminder_24h_sent=True)
