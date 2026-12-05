from django.urls import path

from bookings.views import BookingListView, BookingDetailView

app_name = 'bookings'

urlpatterns = [
    path('', BookingListView.as_view(), name='list'),
    path('<int:pk>/', BookingDetailView.as_view(), name='detail'),
]