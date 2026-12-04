from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView

from listings.models import Listing


# Create your views here.

class ListingListView(ListView):
    model = Listing
    context_object_name = 'listings'
    template_name = 'listings/list.html'

    def get_queryset(self):
        return Listing.objects.filter(status=Listing.StatusChoices.PUBLISHED)


class ListingDetailView(DetailView):
    model = Listing
    context_object_name = 'listing'
    template_name = 'listings/detail.html'


class ListingCreateView(CreateView):
    model = Listing