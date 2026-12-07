from django.test import TestCase
from django.contrib.auth import get_user_model

from accounts.models import Profile


class UserTests(TestCase):
    User = get_user_model()

    def setUp(self):
        self.user = self.User.objects.create_user(
            username='testuser',
            password='test12345'
        )

    def test_create_user(self):
        self.assertIsNotNone(self.user)
        self.assertTrue(self.user.check_password('test12345'))

    def test_username(self):
        self.assertEqual(self.user.username, 'testuser')

    def test_user_is_active(self):
        self.assertIsNotNone(self.user)
        self.assertTrue(self.user.is_active)

    def test_user_profile_created(self):
        self.assertTrue(Profile.objects.filter(user=self.user).exists())