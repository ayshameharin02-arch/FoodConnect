from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import User, Restaurant, NGO
import re

class ExtendedUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'phone', 'address')

class RestaurantRegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'Email address is required.',
            'invalid': 'Please enter a valid email address.'
        }
    )
    phone = forms.CharField(
        max_length=15,
        required=True,
        error_messages={
            'required': 'Phone number is required.'
        }
    )
    address = forms.CharField(widget=forms.Textarea)
    
    class Meta:
        model = Restaurant
        fields = ['restaurant_name', 'license_number', 'description']

    def clean_email(self):
        """Validate email format and uniqueness"""
        email = self.cleaned_data.get('email', '').strip()
        
        # Check if email is empty
        if not email:
            raise ValidationError('Email address cannot be empty.')
        
        # Check if email format is valid
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            raise ValidationError('Please enter a valid email address (e.g., example@domain.com).')
        
        # Check if email already exists
        if User.objects.filter(email=email).exists():
            raise ValidationError('This email address is already registered. Please use a different email.')
        
        return email

    def clean_phone(self):
        """Validate phone number format and uniqueness"""
        phone = self.cleaned_data.get('phone', '').strip()
        
        # Check if phone is empty
        if not phone:
            raise ValidationError('Phone number cannot be empty.')
        
        # Check if phone contains only digits
        if not phone.isdigit():
            raise ValidationError('Phone number must contain only digits.')
        
        # Check if phone length is exactly 10 digits
        if len(phone) != 10:
            raise ValidationError('Phone number must be exactly 10 digits long (Indian format).')
        
        # Check if phone already exists
        if User.objects.filter(phone=phone).exists():
            raise ValidationError('This phone number is already registered. Please use a different number.')
        
        return phone

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            password=self.cleaned_data['password'],
            email=self.cleaned_data['email'],
            phone=self.cleaned_data['phone'],
            address=self.cleaned_data['address'],
            user_type='restaurant'
        )
        restaurant = super().save(commit=False)
        restaurant.user = user
        if commit:
            restaurant.save()
        return user

class NGORegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'Email address is required.',
            'invalid': 'Please enter a valid email address.'
        }
    )
    phone = forms.CharField(
        max_length=15,
        required=True,
        error_messages={
            'required': 'Phone number is required.'
        }
    )
    address = forms.CharField(widget=forms.Textarea)
    
    class Meta:
        model = NGO
        fields = ['ngo_name', 'registration_number', 'description']

    def clean_email(self):
        """Validate email format and uniqueness"""
        email = self.cleaned_data.get('email', '').strip()
        
        # Check if email is empty
        if not email:
            raise ValidationError('Email address cannot be empty.')
        
        # Check if email format is valid
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            raise ValidationError('Please enter a valid email address (e.g., example@domain.com).')
        
        # Check if email already exists
        if User.objects.filter(email=email).exists():
            raise ValidationError('This email address is already registered. Please use a different email.')
        
        return email

    def clean_phone(self):
        """Validate phone number format and uniqueness"""
        phone = self.cleaned_data.get('phone', '').strip()
        
        # Check if phone is empty
        if not phone:
            raise ValidationError('Phone number cannot be empty.')
        
        # Check if phone contains only digits
        if not phone.isdigit():
            raise ValidationError('Phone number must contain only digits.')
        
        # Check if phone length is exactly 10 digits
        if len(phone) != 10:
            raise ValidationError('Phone number must be exactly 10 digits long (Indian format).')
        
        # Check if phone already exists
        if User.objects.filter(phone=phone).exists():
            raise ValidationError('This phone number is already registered. Please use a different number.')
        
        return phone

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            password=self.cleaned_data['password'],
            email=self.cleaned_data['email'],
            phone=self.cleaned_data['phone'],
            address=self.cleaned_data['address'],
            user_type='ngo'
        )
        ngo = super().save(commit=False)
        ngo.user = user
        if commit:
            ngo.save()
        return user

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
