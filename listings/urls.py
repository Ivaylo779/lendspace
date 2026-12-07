from django.urls import path, include
from .views import ListingListView, ListingDetailView, ListingCreateView, ListingUpdateView, ListingDeleteView, \
    CategoryListView, CategoryDetailView, MyListingsView, FavouritesView, FavouriteToggleView, ListingListAPIView, \
    ListingDetailAPIView

app_name = 'listings'
urlpatterns = [
    path('api/list/', ListingListAPIView.as_view(), name='api_list'),
    path('api/<int:pk>/', ListingDetailAPIView.as_view(), name='api_detail'),
    path('personal/', MyListingsView.as_view(), name='mine'),
    path('favourites/', FavouritesView.as_view(), name='favourite'),
    path('categories/', CategoryListView.as_view(), name='categories_list'),
    path('categories/<slug:slug>/', CategoryDetailView.as_view(), name='categories_detail'),
    path('list/', ListingListView.as_view(), name='list'),
    path('create/', ListingCreateView.as_view(), name='create'),
    path('<slug:slug>/', include([
        path('favourite/', FavouriteToggleView.as_view(), name='favourite_toggle'),
        path('', ListingDetailView.as_view(), name='detail'),
        path('update/', ListingUpdateView.as_view(), name='update'),
        path('delete/', ListingDeleteView.as_view(), name='delete'),
    ])),
]