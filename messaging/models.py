from django.db import models
from django.conf import settings
from django.db.models.fields.related import ManyToManyField

from lendspace.models import TimeStampMixin
from listings.models import Listing


# Create your models here.

class Conversation(TimeStampMixin):
    participants = ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='conversations',
    )
    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name='conversations',
    )

    def __str__(self):
        return f"conversation about the {self.listing.title} listing"


class Message(models.Model):
    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='messages',
    )
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages',
    )
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message by {self.sender.username} in a {self.conversation}"