from django.urls import path

from notifications.views import NotificationListView

app_name = 'notifications'

urlpatterns = [
    path('list/', NotificationListView.as_view(), name='list'),
]