from django import forms

from listings.models import Listing


class ListingCreateForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['title', 'description', 'condition', 'city', 'country', 'daily_price']