from django import forms
from home.models import FoodDonation, Restaurant, Complaint, Feedback

class FoodDonationForm(forms.ModelForm):
    class Meta:
        model = FoodDonation
        fields = ['food_name', 'quantity', 'description', 'pickup_address', 'available_until']
        widgets = {
            'available_until': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'pickup_address': forms.Textarea(attrs={'rows': 3}),
        }

class RestaurantProfileForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['restaurant_name', 'license_number', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['subject', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['message', 'rating']
        widgets = {
            'message': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Share your feedback about the Food Donation Network...',
                'class': 'form-control'
            }),
            'rating': forms.RadioSelect(choices=[(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(1, 6)])
        }
        labels = {
            'message': 'Your Feedback',
            'rating': 'Rate Your Experience'        }