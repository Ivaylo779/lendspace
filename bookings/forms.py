

from django import forms
from django.forms import ModelForm, DateInput
from django.utils import timezone

from .models import Booking


class BookingCreateForm(ModelForm):
    class Meta:
        model = Booking
        fields = [
            'start_date',
            'end_date',
            'message'
        ]
        widgets = {
            'start_date': DateInput(attrs={'type': 'date'}),
            'end_date': DateInput(attrs={'type': 'date'})
        }

    def __init__(self, *args, listing, **kwargs):
        self.listing = listing
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date:
            if start_date < timezone.localdate():
                raise forms.ValidationError(
                    'Start date cannot be in the past.'
                )

            if end_date <= start_date:
                raise forms.ValidationError(
                    'End date must be after start date.'
                )

            has_overlap = Booking.objects.filter(
                listing=self.listing,
                status=Booking.BookingStatusChoices.APPROVED,
                start_date__lt=end_date,
                end_date__gt=start_date,
            ).exists()

            if has_overlap:
                raise forms.ValidationError(
                    'This listing is already booked for the selected period.'
                )

        return cleaned_data