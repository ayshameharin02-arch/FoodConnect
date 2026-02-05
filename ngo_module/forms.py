from django import forms
from home.models import NGO, Complaint, FundRequest, Feedback

class NGOProfileForm(forms.ModelForm):
    class Meta:
        model = NGO
        fields = ['ngo_name', 'registration_number', 'description']

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['subject', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }

class FundRequestForm(forms.ModelForm):
    class Meta:
        model = FundRequest
        fields = ['title', 'amount_required', 'reason', 'details']
        widgets = {
            'reason': forms.Textarea(attrs={'rows': 3}),
            'details': forms.Textarea(attrs={'rows': 5}),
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
            'rating': 'Rate Your Experience'
        }
