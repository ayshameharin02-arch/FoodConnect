from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from home.models import User, Restaurant, NGO, FoodDonation, Complaint, Feedback
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.utils import timezone

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.user_type == 'admin':
            return view_func(request, *args, **kwargs)
        messages.error(request, "Access denied. Admin only.")
        return redirect('login_page')
    return wrapper

@admin_required
def admin_home(request):
    # Stats for dashboard
    total_restaurants = Restaurant.objects.count()
    total_ngos = NGO.objects.count()
    total_donations = FoodDonation.objects.count()
    pending_complaints = Complaint.objects.filter(is_replied=False).count()
    
    context = {
        'total_restaurants': total_restaurants,
        'total_ngos': total_ngos,
        'total_donations': total_donations,
        'pending_complaints': pending_complaints,
    }
    return render(request, 'admin_module/dashboard.html', context)

@admin_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password changed successfully!')
            return redirect('admin_home')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'admin_module/change_password.html', {'form': form})

@admin_required
def view_restaurants(request):
    restaurants = Restaurant.objects.all().order_by('-created_at')
    return render(request, 'admin_module/view_restaurants.html', {'restaurants': restaurants})

@admin_required
def approve_restaurant(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    restaurant.is_approved = True
    restaurant.save()
    messages.success(request, f"Restaurant {restaurant.restaurant_name} approved.")
    return redirect('view_restaurants')

@admin_required
def view_ngos(request):
    ngos = NGO.objects.all().order_by('-created_at')
    return render(request, 'admin_module/view_ngos.html', {'ngos': ngos})

@admin_required
def approve_ngo(request, pk):
    ngo = get_object_or_404(NGO, pk=pk)
    ngo.is_approved = True
    ngo.save()
    messages.success(request, f"NGO {ngo.ngo_name} approved.")
    return redirect('view_ngos')

@admin_required
def view_complaints(request):
    complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'admin_module/view_complaints.html', {'complaints': complaints})

@admin_required
def reply_complaint(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    if request.method == 'POST':
        reply = request.POST.get('reply')
        complaint.reply = reply
        complaint.is_replied = True
        complaint.replied_at = timezone.now()
        complaint.save()
        messages.success(request, "Reply sent.")
        return redirect('view_complaints')
    return render(request, 'admin_module/reply_complaint.html', {'complaint': complaint})

@admin_required
def view_feedback(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'admin_module/view_feedback.html', {'feedbacks': feedbacks})

@admin_required
def view_donated_restaurant(request):
    # Viewing donations made by restaurants
    donations = FoodDonation.objects.all().order_by('-created_at')
    return render(request, 'admin_module/view_donations.html', {'donations': donations, 'title': 'All Food Donations'})

@admin_required
def view_food_approved_ngo(request):
    # Viewing donations that are approved and picked by NGO
    donations = FoodDonation.objects.filter(status='approved').order_by('-created_at')
    return render(request, 'admin_module/view_donations.html', {'donations': donations, 'title': 'Approved Food Donations'})

@admin_required
def view_food_rejected_ngo(request):
    # Viewing donations that are rejected
    donations = FoodDonation.objects.filter(status='rejected').order_by('-created_at')
    return render(request, 'admin_module/view_donations.html', {'donations': donations, 'title': 'Rejected Food Donations'})
