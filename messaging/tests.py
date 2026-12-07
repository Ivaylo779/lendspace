from django.contrib.auth import get_user_model
from django.test import TestCase

from listings.models import Listing
from messaging.forms import MessageForm
from messaging.models import Conversation, Message


# Create your tests here.
class ConversationTests(TestCase):
    User = get_user_model()
    def setUp(self):
        self.user2 = self.User.objects.create_user(
            username="user2",
            password='test12345'
        )
        self.user1 = self.User.objects.create_user(
            username='user1',
            password='test12345',
        )

        self.listing = Listing.objects.create(
            owner=self.user1,
            title='Test listing',
            description='Test description',
            city='Sofia',
            country='Bulgaria',
            lending_type=Listing.LendingTypeChoices.FREE,
        )
        self.conversation = Conversation.objects.create(
            listing=self.listing,
        )

        self.conversation.participants.add(self.user1, self.user2)

    def test_conversations_have_two_participants(self):
        self.assertEqual(self.conversation.participants.count(), 2)
        self.assertIn(self.user1, self.conversation.participants.all())

    def test_create_message(self):
        message = Message.objects.create(
            conversation=self.conversation,
            sender=self.user2,
            content='Hello!',
        )

        self.assertEqual(self.conversation.messages.count(),1)
        self.assertEqual(message.sender, self.user2)
        self.assertEqual(message.content, 'Hello!')


    def test_massage_is_not_seen_by_default(self):
        message = Message.objects.create(
            conversation=self.conversation,
            sender=self.user2,
            content='Hello!',
        )

        self.assertFalse(message.is_read)

    def test_deleting_a_conversations_deletes_all_messages(self):
        Message.objects.create(
            conversation=self.conversation,
            sender=self.user2,
            content='Hello!',
        )
        self.conversation.delete()

        self.assertEqual(Message.objects.count(), 0)


    def test_empty_message_is_not_valid(self):
        form = MessageForm(data={
            'content': ''
        })

        self.assertFalse(form.is_valid())

    def test_message_with_spaces_only_is_invalid(self):
        form = MessageForm(data={
            'content': '          '
        })

        self.assertFalse(form.is_valid())