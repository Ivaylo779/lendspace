from datetime import timedelta
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone
from bookings.forms import BookingCreateForm
from bookings.models import Booking
from listings.models import Listing


class BookingFormTests(TestCase):
    User = get_user_model()

    def setUp(self):
        self.user = self.User.objects.create_user(
            username='testuser',
            password='test12345'
        )

        self.listing = Listing.objects.create(
            owner=self.user,
            title='Test listing',
            description='Test description',
            city='Sofia',
            country='Bulgaria',
            lending_type='free'
        )

    def test_end_date_before_start_date(self):
        start_date = timezone.localdate() + timedelta(days=10)
        end_date = start_date - timedelta(days=2)

        form_data = {
            'start_date': start_date,
            'end_date': end_date,
            'message': 'Test booking'
        }

        form = BookingCreateForm(data=form_data, listing=self.listing)

        self.assertFalse(form.is_valid())

    def test_end_date_after_start_date(self):
        start_date = timezone.localdate() + timedelta(days=10)
        end_date = start_date + timedelta(days=2)

        form_data = {
            'start_date': start_date,
            'end_date': end_date,
            'message': 'Test booking'
        }

        form = BookingCreateForm(data=form_data, listing=self.listing)

        self.assertTrue(form.is_valid())

    def test_start_date_in_the_past(self):
        start_date = timezone.localdate() - timedelta(days=2)
        end_date = timezone.localdate() + timedelta(days=2)

        form_data = {
            'start_date': start_date,
            'end_date': end_date,
            'message': 'Test booking'
        }

        form = BookingCreateForm(data=form_data, listing=self.listing)

        self.assertFalse(form.is_valid())


    def test_no_start_date(self):
        end_date = timezone.localdate() + timedelta(days=10)

        form_data = {
            'start_date': '',
            'end_date': end_date,
            'message': 'Test booking'
        }

        form = BookingCreateForm(data=form_data, listing=self.listing)

        self.assertFalse(form.is_valid())

    def test_overlapping_approved_bookings(self):
        start_time = timezone.localdate() + timedelta(days=10)
        end_time = timezone.localdate() + timedelta(days=3)

        Booking.objects.create(
            listing=self.listing,
            borrower=self.user,
            start_date=start_time,
            end_date=end_time,
            status=Booking.BookingStatusChoices.APPROVED,
            daily_price=0,
            total_price=0,
        )

        form_data = {
            'start_date': start_time,
            'end_date': end_time,
            'message': 'Test booking'
        }

        form = BookingCreateForm(data=form_data, listing=self.listing)

        self.assertFalse(form.is_valid())