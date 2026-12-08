from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView

from notifications.models import Notification


# Create your views here.

class NotificationListView(LoginRequiredMixin, ListView):
    model = Notification
    context_object_name = 'notifications'
    template_name = 'notifications/list.html'

    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user).order_by('-created_at')
