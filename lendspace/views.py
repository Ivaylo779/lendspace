from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from listings.models import Listing, Category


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

