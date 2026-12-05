from django.views.generic import ListView, DetailView

from .models import Booking


# Create your views here.

class BookingListView(ListView):
    model = Booking
    context_object_name = 'bookings'
    template_name = 'bookings/list.html'


class BookingDetailView(DetailView):
    model = Booking
    template_name = 'bookings/detail.html'