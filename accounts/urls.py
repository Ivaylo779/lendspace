from django.urls import path, include
from accounts.views import RegisterView, LoginPageView, ProfileDetailView, ProfileUpdateView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginPageView.as_view(), name='login'),
    path('profile/<str:username>/', include([
        path('', ProfileDetailView.as_view(), name='profile-detail'),
        path('edit/', ProfileUpdateView.as_view(), name='profile-edit'),
    ])),
]