from django.contrib import admin

from accounts.models import LendSpaceUser, Profile

# Register your models here.

admin.site.register(LendSpaceUser)
admin.site.register(Profile)