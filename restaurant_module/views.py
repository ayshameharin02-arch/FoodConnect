from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from home.models import User, Restaurant, FoodDonation, Complaint, Feedback
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.utils import timezone
from .forms import FoodDonationForm, RestaurantProfileForm, ComplaintForm, FeedbackForm

def restaurant_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.user_type == 'restaurant':
            if hasattr(request.user, 'restaurant_profile'):
                if request.user.restaurant_profile.is_approved:
                    return view_func(request, *args, **kwargs)
                else:
                    messages.warning(request, "Your account is pending admin approval.")
                    return redirect('index')
            else:
                messages.error(request, "Restaurant profile not found.")
                return redirect('index')
        messages.error(request, "Access denied. Restaurant only.")
        return redirect('login_page')
    return wrapper

@restaurant_required
def restaurant_home(request):
    restaurant = request.user.restaurant_profile
    pending_donations = FoodDonation.objects.filter(restaurant=restaurant, status='pending').count()
    approved_donations = FoodDonation.objects.filter(restaurant=restaurant, status='approved').count()
    rejected_donations = FoodDonation.objects.filter(restaurant=restaurant, status='rejected').count()
    
    recent_donations = FoodDonation.objects.filter(restaurant=restaurant).order_by('-created_at')[:5]
    
    context = {
        'pending_donations': pending_donations,
        'approved_donations': approved_donations,
        'rejected_donations': rejected_donations,
        'recent_donations': recent_donations,
    }
    return render(request, 'restaurant/dashboard.html', context)

@restaurant_required
def add_remaining_food(request):
    if request.method == 'POST':
        form = FoodDonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.restaurant = request.user.restaurant_profile
            donation.save()
            messages.success(request, "Food donation added successfully!")
            return redirect('view_remaining_food')
    else:
        form = FoodDonationForm()
    return render(request, 'restaurant/add_food.html', {'form': form})

@restaurant_required
def view_remaining_food(request):
    donations = FoodDonation.objects.filter(restaurant=request.user.restaurant_profile, status='pending').order_by('-created_at')
    return render(request, 'restaurant/view_food.html', {'donations': donations, 'title': 'Pending Food Donations'})

@restaurant_required
def edit_remaining_food(request, pk):
    donation = get_object_or_404(FoodDonation, pk=pk, restaurant=request.user.restaurant_profile)
    if request.method == 'POST':
        form = FoodDonationForm(request.POST, instance=donation)
        if form.is_valid():
            form.save()
            messages.success(request, "Donation updated successfully!")
            return redirect('view_remaining_food')
    else:
        form = FoodDonationForm(instance=donation)
    return render(request, 'restaurant/edit_food.html', {'form': form, 'donation': donation})

@restaurant_required
def delete_remaining_food(request, pk):
    donation = get_object_or_404(FoodDonation, pk=pk, restaurant=request.user.restaurant_profile)
    donation.delete()
    messages.success(request, "Donation deleted.")
    return redirect('view_remaining_food')

@restaurant_required
def view_food_request(request):
    # In this logic, 'pending' are requests waiting for someone to pick up
    # However, usually a request means an NGO has clicked "Request"
    # So we'll show donations where an NGO is assigned but status is pending/approved
    donations = FoodDonation.objects.filter(restaurant=request.user.restaurant_profile).exclude(ngo=None).order_by('-created_at')
    return render(request, 'restaurant/view_requests.html', {'donations': donations})

@restaurant_required
def view_food_accept_request(request):
    donations = FoodDonation.objects.filter(restaurant=request.user.restaurant_profile, status='approved').order_by('-created_at')
    return render(request, 'restaurant/view_requests.html', {'donations': donations, 'title': 'Accepted Requests'})

@restaurant_required
def view_food_reject_request(request):
    donations = FoodDonation.objects.filter(restaurant=request.user.restaurant_profile, status='rejected').order_by('-created_at')
    return render(request, 'restaurant/view_requests.html', {'donations': donations, 'title': 'Rejected Requests'})

@restaurant_required
def approve_food_request(request, pk):
    donation = get_object_or_404(FoodDonation, pk=pk, restaurant=request.user.restaurant_profile)
    donation.status = 'approved'
    donation.save()
    messages.success(request, f"Food request '{donation.food_name}' has been approved!")
    return redirect('view_food_request')

@restaurant_required
def reject_food_request(request, pk):
    donation = get_object_or_404(FoodDonation, pk=pk, restaurant=request.user.restaurant_profile)
    donation.status = 'rejected'
    donation.save()
    messages.error(request, f"Food request '{donation.food_name}' has been rejected!")
    return redirect('view_food_request')

@restaurant_required
def view_profile(request):
    restaurant = request.user.restaurant_profile
    return render(request, 'restaurant/view_profile.html', {'restaurant': restaurant})

@restaurant_required
def edit_profile(request):
    user = request.user
    restaurant = user.restaurant_profile
    if request.method == 'POST':
        form = RestaurantProfileForm(request.POST, instance=restaurant)
        if form.is_valid():
            # Update user fields first
            user.phone = request.POST.get('phone')
            user.address = request.POST.get('address')
            user.email = request.POST.get('email')
            user.save()
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('view_profile')
    else:
        form = RestaurantProfileForm(instance=restaurant)
    return render(request, 'restaurant/edit_profile.html', {'form': form})

@restaurant_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password changed successfully!')
            return redirect('restaurant_home')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'restaurant/change_password.html', {'form': form})

@restaurant_required
def send_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.save()
            messages.success(request, "Complaint sent successfully!")
            return redirect('view_reply')
    else:
        form = ComplaintForm()
    return render(request, 'restaurant/send_complaint.html', {'form': form})

@restaurant_required
def view_reply(request):
    complaints = Complaint.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'restaurant/view_replies.html', {'complaints': complaints})
@restaurant_required
def send_feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            rating = feedback.rating
            messages.success(request, f"Thank you for your {rating}⭐ feedback! We appreciate your input.")
            return redirect('restaurant_home')
    else:
        form = FeedbackForm()
    return render(request, 'restaurant/send_feedback.html', {'form': form})

@restaurant_required
def view_feedback_history(request):
    feedbacks = Feedback.objects.filter(user=request.user).order_by('-created_at')
    avg_rating = 0
    if feedbacks.exists():
        avg_rating = sum([f.rating for f in feedbacks]) / len(feedbacks)
    context = {
        'feedbacks': feedbacks,
        'avg_rating': round(avg_rating, 1),
    }
    return render(request, 'restaurant/view_feedback_history.html', context)