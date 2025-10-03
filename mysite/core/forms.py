from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class SignUp(UserCreationForm):
    email=forms.EmailField(required=True, widget=forms.EmailInput(attrs= { 'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Email'}))
    
    username = forms.CharField(required=False, widget= forms.TextInput(attrs= {'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Username'}))
    
    password1 = forms.CharField(required=False, widget= forms.PasswordInput(attrs={'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Password'}))
    
    password2 = forms.CharField(widget= forms.PasswordInput(attrs= {'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Confirm Password'}))
    
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password1', 'password2')
        
class EmailLoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Email'}))
    
    password= forms.CharField(widget=forms.PasswordInput(attrs={ 'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Password'}))