from django.urls import path

from .views import ConversationCreateView, ConversationView, ConversationListView

app_name = 'messages'
urlpatterns = [
    path('start/<int:listing_id>/', ConversationCreateView.as_view(), name='create_conversation'),
    path('<int:pk>/', ConversationView.as_view(), name='conversation'),
    path('list/', ConversationListView.as_view(), name='conversations_list'),
]