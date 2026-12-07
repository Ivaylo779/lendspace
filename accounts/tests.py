from django.test import TestCase
from django.contrib.auth import get_user_model

from accounts.models import Profile


class UserTests(TestCase):
    User = get_user_model()

    def test_create_user(self):
        user = self.User.objects.create_user(
            username='testuser',
            password='test12345'
        )

        self.assertIsNotNone(user)
        self.assertTrue(user.check_password('test12345'))

    def test_username(self):
        user = self.User.objects.create_user(
            username='testuser',
            password='test12345'
        )

        self.assertEqual(user.username, 'testuser')

    def test_user_is_active(self):
        user = self.User.objects.create_user(
            username='testuser',
            password='test12345'
        )
        self.assertIsNotNone(user)
        self.assertTrue(user.is_active)

    def test_user_profile_created(self):
        User = get_user_model()

        user = User.objects.create_user(
            username='testuser',
            password='test12345'
        )

        self.assertTrue(Profile.objects.filter(user=user).exists())