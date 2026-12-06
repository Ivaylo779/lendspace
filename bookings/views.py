from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView, DetailView

from listings.models import Listing
from .models import Booking


# Create your views here.

class BookingListView(LoginRequiredMixin, ListView):
    model = Booking
    context_object_name = 'bookings'
    template_name = 'bookings/list.html'
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['incoming'] = Booking.objects.filter(
            listing__owner=self.request.user
        ).select_related('listing', 'borrower')

        context['outgoing'] = Booking.objects.filter(
            borrower=self.request.user
        ).select_related('listing', 'listing__owner')

        return context

class BookingDetailView(LoginRequiredMixin, DetailView):
    model = Booking
    context_object_name = 'booking'
    template_name = 'bookings/detail.html'

    def get_queryset(self):
        return Booking.objects.filter(
            Q(borrower=self.request.user) | Q(listing__owner=self.request.user)
        ).select_related(
            'listing',
            'listing__owner',
            'borrower',
        )


class BookingActionView(LoginRequiredMixin, DetailView):
    model = Booking
    context_object_name = 'booking'

    def post(self, request, *args, **kwargs):
        booking = get_object_or_404(
            Booking.objects.select_related('listing'),
            pk=kwargs['pk'],
        )

        if booking.listing.owner != request.user:
            raise PermissionDenied

        if booking.status != Booking.BookingStatusChoices.PENDING:
            raise PermissionDenied

        action = request.POST.get('action')

        if action == 'approve':
            listing = Listing.objects.get(pk=booking.listing.id)

            has_overlap = Booking.objects.filter(
                listing=listing,
                status=Booking.BookingStatusChoices.APPROVED,
                start_date__lt=booking.end_date,
                end_date__gt=booking.start_date,
            ).exclude(pk=booking.pk).exists()

            if has_overlap:
                return redirect('bookings:detail', pk=booking.pk)

            booking.status = Booking.BookingStatusChoices.APPROVED
            booking.save()

        elif action == 'reject':
            booking.status = Booking.BookingStatusChoices.REJECTED
            booking.save()

        else:
            raise PermissionDenied

        return redirect('bookings:detail', pk=booking.pk)


class MyBookingsView(LoginRequiredMixin, ListView):
    model = Booking
    context_object_name = 'bookings'
    template_name = 'bookings/mine.html'

    def get_queryset(self):
        return Booking.objects.filter(borrower=self.request.user)