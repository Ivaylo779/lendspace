from django import forms
from listings.models import Listing, ListingImage


class ListingBaseForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['title', 'description', 'condition', 'city', 'country', 'daily_price']

    def clean_daily_price(self):
        price = self.cleaned_data['daily_price']

        if price is not None and price <= 0:
            raise forms.ValidationError(
                'Daily price must be greater than zero.'
            )

        return price


class ListingCreateForm(ListingBaseForm):
    ...


class ListingUpdateForm(ListingBaseForm):
    ...

class ListingImageForm(forms.ModelForm):
    class Meta:
        model = ListingImage
        fields = ['image', 'alt_text']

        widgets = {
            'image': forms.FileInput(
                attrs={
                    'class': 'form-control',
                }
            ),
        }