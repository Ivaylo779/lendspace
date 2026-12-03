from django.contrib.auth.models import User, AbstractUser
from django.db import models

from lendspace.models import TimeStampMixin


# Create your models here.

class LendSpaceUser(AbstractUser):
    ...



class Profile(TimeStampMixin):
    user = models.OneToOneField(LendSpaceUser, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='profile_pics')
    bio = models.TextField(blank=True)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
