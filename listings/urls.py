from django.urls import path

from listings.views import ListingListView, ListingDetailView

app_name = 'listings'
urlpatterns = [
    path('list', ListingListView.as_view(), name='list'),
    path('<slug:slug>', ListingDetailView.as_view(), name='detail'),
    path('create/', ListingCreateView.as_view(), name='create'),
]