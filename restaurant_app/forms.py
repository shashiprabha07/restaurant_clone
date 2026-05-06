from django import forms
from .models import Signup, Restaurant, Menu


class SignupForm(forms.ModelForm):
    class Meta:
        model = Signup
        fields = '__all__'


class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = '__all__'


class MenuForm(forms.ModelForm):
    class Meta:
        model = Menu
        fields = '__all__'