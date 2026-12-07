from django.urls import path

from .views import ConversationCreateView, ConversationView

app_name = 'messages'
urlpatterns = [
    path('start/<int:listing_id>/', ConversationCreateView.as_view(), name='create_conversation'),
    path('<int:pk>/', ConversationView.as_view(), name='conversation'),
]