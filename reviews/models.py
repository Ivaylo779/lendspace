from django.db import models
from django.conf import settings
from django.db.models.fields import PositiveSmallIntegerField

from bookings.models import Booking
from lendspace.models import TimeStampMixin


# Create your models here.

class Review(TimeStampMixin):
    class RatingChoices(models.IntegerChoices):
        ONE = 1
        TWO = 2
        THREE = 3
        FOUR = 4
        FIVE = 5

    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='review',
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    body = models.TextField(blank=True)
    rating = PositiveSmallIntegerField(choices=RatingChoices.choices)