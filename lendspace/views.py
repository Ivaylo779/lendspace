from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.views.generic import TemplateView

from bookings.models import Booking
from listings.models import Listing, Category, Favourite


class HomePageView(TemplateView):
    template_name = 'pages/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['featured_listings'] = Listing.objects.filter(
            status=Listing.StatusChoices.PUBLISHED
        ).select_related('owner').prefetch_related('listing_images').order_by('-created_at')[:10]

        context['categories'] = Category.objects.order_by('-name')[:8]

        return context



class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user

        context['listing_count'] = Listing.objects.filter(owner=user).count()

        context['pending_count'] = Booking.objects.filter(
            listing__owner=user,
            status=Booking.BookingStatusChoices.PENDING
        ).count()

        context['active_bookings'] = Booking.objects.filter(
            Q(borrower=user) | Q(listing__owner=user),
            status=Booking.BookingStatusChoices.APPROVED
        ).select_related(
            'listing',
            'listing__owner',
            'borrower',
        ).order_by('start_date')[:9]

        context['recent_listings'] = Listing.objects.filter(
            owner=user,
        ).select_related('owner').prefetch_related('listing_images', 'categories').order_by('-created_at')[:10]

        context['favourite_count'] = Favourite.objects.filter(
            user=user
        ).count()

        return context