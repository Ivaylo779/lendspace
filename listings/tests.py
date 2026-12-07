from django.contrib.auth import get_user_model
from django.test import TestCase
from listings.models import Listing


# Create your tests here.
class ListingTests(TestCase):
    User = get_user_model()

    def setUp(self):
        self.user = self.User.objects.create_user(
            username='testuser',
            password='test12345',
        )

        self.listing = Listing.objects.create(
            owner=self.user,
            title='Test listing',
            description='Test description',
            condition=Listing.ConditionChoices.GOOD,
            city='Sofia',
            country='Bulgaria',
            lending_type=Listing.LendingTypeChoices.FREE,
        )


    def test_listing_is_created(self):
        self.assertEqual(Listing.objects.count(), 1)
        self.assertEqual(self.listing.owner, self.user)
        self.assertEqual(self.listing.title, 'Test listing')

    def test_slug(self):
        self.assertEqual(self.listing.slug, 'testuser-test-listing')


    def test_duplicate_slug(self):
        first_listing = self.listing
        second_listing = Listing.objects.create(
            owner=self.user,
            title='Test listing',
            description='Test description',
            condition=Listing.ConditionChoices.GOOD,
            city='Sofia',
            country='Bulgaria',
            lending_type=Listing.LendingTypeChoices.FREE,
        )

        self.assertEqual(first_listing.slug, 'testuser-test-listing')
        self.assertEqual(second_listing.slug, 'testuser-test-listing-2')


    def test_default_condition(self):
        listing = Listing.objects.create(
            owner=self.user,
            title='Test listing',
            description='Test description',
            city='Sofia',
            country='Bulgaria',
            lending_type=Listing.LendingTypeChoices.FREE,
        )

        self.assertEqual(listing.condition, Listing.ConditionChoices.FAIR)