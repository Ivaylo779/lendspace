from django.contrib.auth.models import User, AbstractUser
from django.db import models

# Create your models here.

class LendSpaceUser(AbstractUser):
    ...



class Profile(models.Model):
    user = models.OneToOneField(LendSpaceUser, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='profile_pics')
    bio = models.TextField(blank=True)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)