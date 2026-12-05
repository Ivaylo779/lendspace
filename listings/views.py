from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import ListingCreateForm, ListingBaseForm
from .models import Listing, Category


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

    def get_queryset(self):
        queryset = Listing.objects.filter(status=Listing.StatusChoices.PUBLISHED)

        if self.request.user.is_authenticated:
            queryset |= Listing.objects.filter(owner=self.request.user)

        return queryset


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



class CategoryListView(ListView):
    model = Category
    context_object_name = 'categories'
    template_name = 'categories/list.html'


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'categories/detail.html'