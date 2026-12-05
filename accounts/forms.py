from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.forms import ModelForm
from .models import Profile


class RegistrationForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        fields = ['username', 'email', 'first_name', 'last_name']


class ProfileEditForm(ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar', 'bio', 'city', 'country']
