from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework.generics import ListAPIView, RetrieveAPIView

from bookings.forms import BookingCreateForm
from .forms import ListingCreateForm, ListingBaseForm
from .models import Listing, Category, Favourite
from .serializers import ListingSerializer


# Create your views here.

class ListingListView(ListView):
    model = Listing
    context_object_name = 'listings'
    template_name = 'listings/list.html'
    paginate_by = 21

    def get_queryset(self):
        queryset = Listing.objects.filter(
            status=Listing.StatusChoices.PUBLISHED
        )

        filter_search = self.request.GET.get('q')
        filter_location = self.request.GET.get('location')

        if filter_search:
            queryset = queryset.filter(
                Q(title__icontains=filter_search) |
                Q(description__icontains=filter_search)
            )

        if filter_location:
            queryset = queryset.filter(
                Q(city__icontains=filter_location) |
                Q(country__icontains=filter_location)
            )

        return queryset

class ListingDetailView(DetailView):
    model = Listing
    context_object_name = 'listing'
    template_name = 'listings/detail.html'

    def get_queryset(self):
        queryset = Listing.objects.filter(status=Listing.StatusChoices.PUBLISHED)

        if self.request.user.is_authenticated:
            queryset |= Listing.objects.filter(owner=self.request.user)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        form = kwargs.get('booking_form') or BookingCreateForm(listing=self.object)

        context['booking_form'] = form

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        if not request.user.is_authenticated:
            return redirect('login')

        if self.object.owner == request.user:
            raise PermissionDenied

        form = BookingCreateForm(
            request.POST,
            listing=self.object,
        )

        if form.is_valid():
            booking = form.save(commit=False)

            booking.listing = self.object
            booking.borrower = request.user
            booking.daily_price = self.object.daily_price

            if self.object.daily_price is not None:
                days = (booking.end_date - booking.start_date).days
                booking.total_price = booking.daily_price * days
            else:
                booking.total_price = 0

            booking.save()

            return redirect('bookings:detail', pk=booking.pk)

        return self.render_to_response(self.get_context_data(booking_form=form))

class ListingCreateView(LoginRequiredMixin, CreateView):
    model = Listing
    form_class = ListingCreateForm
    template_name = 'listings/form.html'

    def get_success_url(self):
        return reverse('listings:detail', kwargs={'slug': self.object.slug})

    def form_valid(self, form):
        form.instance.owner = self.request.user

        if form.cleaned_data['daily_price'] is None:
            form.instance.lending_type = Listing.LendingTypeChoices.FREE
        else:
            form.instance.lending_type = Listing.LendingTypeChoices.PAID

        form.instance.status = Listing.StatusChoices.PUBLISHED

        return super().form_valid(form)


class ListingUpdateView(LoginRequiredMixin, UpdateView):
    model = Listing
    form_class = ListingBaseForm
    template_name = 'listings/form.html'

    def get_success_url(self):
        return reverse('listings:detail', kwargs={'slug': self.object.slug})

    def get_queryset(self):
        return Listing.objects.filter(owner=self.request.user)

    def form_valid(self, form):
        if form.cleaned_data['daily_price'] is None:
            form.instance.lending_type = Listing.LendingTypeChoices.FREE
        else:
            form.instance.lending_type = Listing.LendingTypeChoices.PAID

        return super().form_valid(form)



class ListingDeleteView(LoginRequiredMixin, DeleteView):
    model = Listing
    template_name = 'listings/confirm_delete.html'
    success_url = reverse_lazy('listings:list')

    def get_queryset(self):
        return Listing.objects.filter(owner=self.request.user)



class MyListingsView(LoginRequiredMixin, ListView):
    model = Listing
    context_object_name = 'listings'
    template_name = 'listings/mine.html'

    def get_queryset(self):
        return Listing.objects.filter(owner=self.request.user).order_by('-created_at')


class FavouritesView(LoginRequiredMixin, ListView):
    model = Listing
    context_object_name = 'listings'
    template_name = 'listings/favourites.html'

    def get_queryset(self):
        return Listing.objects.filter(
            favourites__user=self.request.user,
            status=Listing.StatusChoices.PUBLISHED
        ).select_related('owner').prefetch_related('listing_images', 'categories').order_by('-created_at')


class FavouriteToggleView(LoginRequiredMixin, DetailView):
    model = Listing
    context_object_name = 'listings'

    def post(self, request, *args, **kwargs):
        listing = get_object_or_404(Listing, slug=kwargs.get('slug'),status=Listing.StatusChoices.PUBLISHED)

        if listing.owner == request.user:
            raise PermissionDenied

        favourite, created = Favourite.objects.get_or_create(user=request.user, listing=listing)

        if not created:
            favourite.delete()

        return redirect('listings:detail', slug=listing.slug)


class CategoryListView(ListView):
    model = Category
    context_object_name = 'categories'
    template_name = 'categories/list.html'


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'categories/detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['listings'] = self.object.listings.filter(
            status=Listing.StatusChoices.PUBLISHED
        ).select_related(
            'owner'
        ).prefetch_related(
            'listing_images',
            'categories',
        ).order_by('-created_at')

        return context


class ListingListAPIView(ListAPIView):
    queryset = Listing.objects.filter(status=Listing.StatusChoices.PUBLISHED)
    serializer_class = ListingSerializer
    filterset_fields = [
        'city',
        'country',
        'condition',
        'lending_type',
    ]

class ListingDetailAPIView(RetrieveAPIView):
    queryset = Listing.objects.filter(status=Listing.StatusChoices.PUBLISHED)
    serializer_class = ListingSerializer