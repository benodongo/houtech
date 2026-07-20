# forms.py
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label='Full Name', widget=forms.TextInput(attrs={'placeholder': ' ', 'required': 'required', 'class': 'md-input'}))
    phone = forms.CharField(max_length=20, label='Phone Number', widget=forms.TextInput(attrs={'placeholder': ' ', 'required': 'required', 'class': 'md-input'}))
    email = forms.EmailField(label='Email Address', widget=forms.TextInput(attrs={'placeholder': ' ', 'required': 'required', 'class': 'md-input'}))
    subject = forms.CharField(max_length=200, label='Subject', widget=forms.TextInput(attrs={'placeholder': ' ', 'required': 'required', 'class': 'md-input'}))
    message = forms.CharField(label='Your Message', widget=forms.Textarea(attrs={'placeholder': ' ', 'required': 'required', 'class': 'md-input'}))
