from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth.validators import UnicodeUsernameValidator
from lendspace.models import TimeStampMixin


# Create your models here.

class LendSpaceUser(AbstractUser):
    username = models.CharField(
        max_length=25,
        unique=True,
        help_text=(
            "Required. 25 characters or fewer. Letters, digits and @/./+/-/_ only."
        ),
        validators=[UnicodeUsernameValidator()],
        error_messages={
            "unique": "A user with that username already exists.",
        },
    )

    def __str__(self):
        return f"User {self.username}"



class Profile(TimeStampMixin):
    user = models.OneToOneField(LendSpaceUser, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='profile_pics', blank=True)
    bio = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.user.username}\'s profile"
