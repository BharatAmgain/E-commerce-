from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile, Address


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['phone', 'avatar']


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['full_name', 'phone', 'address_line_1', 'address_line_2',
                  'city', 'state', 'postal_code', 'country', 'is_default']
        widgets = {
            'address_line_1': forms.TextInput(attrs={'placeholder': 'Street address, P.O. box, company name'}),
            'address_line_2': forms.TextInput(attrs={'placeholder': 'Apartment, suite, unit, building, floor, etc.'}),
        }