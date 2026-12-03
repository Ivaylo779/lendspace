from django.conf import settings
from django.db import models

from bookings.models import Booking


# Create your models here.

class Notification(models.Model):
    class NotifTypeChoices(models.TextChoices):
        BOOKING_REQUEST = 'booking_request', 'Booking Request'
        BOOKING_APPROVED = 'booking_approved', 'Booking Approved'
        BOOKING_REJECTED = 'booking_rejected', 'Booking Rejected'
        BOOKING_COMPLETED = 'booking_completed', 'Booking Completed'
        NEW_MESSAGE = 'new_message', 'New Message'
        RETURN_REMINDER = 'return_reminder', 'Return Reminder'

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications',
    )
    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='notifications',
    )
    title = models.CharField(max_length=100)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    notification_type = models.CharField(max_length=20, choices=NotifTypeChoices.choices)
