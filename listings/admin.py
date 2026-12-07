from django.contrib import admin

from listings.models import ListingImage, Listing, Category, Favourite

# Register your models here.

admin.site.register(Category)
admin.site.register(Listing)
admin.site.register(ListingImage)
admin.site.register(Favourite)