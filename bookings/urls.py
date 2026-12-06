from django.urls import path, include

from bookings.views import BookingListView, BookingDetailView, BookingActionView

app_name = 'bookings'

urlpatterns = [
    path('', BookingListView.as_view(), name='list'),
    path('<int:pk>/', include([
        path('', BookingDetailView.as_view(), name='detail'),
        path('action/', BookingActionView.as_view(), name='action'),
    ])),
]