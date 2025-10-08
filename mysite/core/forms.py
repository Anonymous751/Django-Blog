from dataclasses import field
from pyexpat import model
from django import forms
from .models import Task , Comment
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from . import models

class SignUp(UserCreationForm):
    email= forms.EmailField(required=True, widget=forms.EmailInput(attrs= { 'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Email'}))
    
    username = forms.CharField(required=False, widget= forms.TextInput(attrs= {'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Username'}))
    
    password1 = forms.CharField(required=False, widget= forms.PasswordInput(attrs={'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Password'}))
    
    password2 = forms.CharField(widget= forms.PasswordInput(attrs= {'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Confirm Password'}))
    
    class Meta:
        model = CustomUser
        fields = ('username', 'email', "profile_picture", 'password1', 'password2')
        
class EmailLoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Email'}))
    
    password= forms.CharField(widget=forms.PasswordInput(attrs={ 'class': 'px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
        'placeholder': 'Password'}))
    
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'tags']  # add tags here
        widgets = {
            'title': forms.TextInput(attrs={
                'class':'flex-1 px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
                'placeholder': 'Task Title'
            }),
            'description': forms.TextInput(attrs={
                'class':'flex-1 px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
                'placeholder': 'Task Description'
            }),
            'tags': forms.SelectMultiple(attrs={
                'class':'flex-1 px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-400 dark:bg-gray-700 dark:border-gray-600 dark:text-gray-100',
                'placeholder': 'Select Tags'
            }),
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model= CustomUser
        fields= ['username', 'email', 'profile_picture']
        widgets={
            'username': forms.TextInput(attrs={'class': 'input-field'}),
            'email' : forms.EmailInput(attrs={'class': 'input-field'})
        }
        

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Add a comment...',
                'class': 'w-full p-2 border rounded-lg dark:bg-gray-700 dark:text-gray-100'
            })
        }