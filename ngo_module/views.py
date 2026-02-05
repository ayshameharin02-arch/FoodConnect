from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from home.models import User, NGO, Restaurant, FoodDonation, Complaint, FundRequest, Feedback
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from .forms import NGOProfileForm, ComplaintForm, FundRequestForm, FeedbackForm

def ngo_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.user_type == 'ngo':
            if hasattr(request.user, 'ngo_profile'):
                if request.user.ngo_profile.is_approved:
                    return view_func(request, *args, **kwargs)
                else:
                    messages.warning(request, "Your account is pending admin approval.")
                    return redirect('index')
            else:
                messages.error(request, "NGO profile not found.")
                return redirect('index')
        messages.error(request, "Access denied. NGO only.")
        return redirect('login_page')
    return wrapper

@ngo_required
def ngo_home(request):
    ngo = request.user.ngo_profile
    my_requests_count = FoodDonation.objects.filter(ngo=ngo).count()
    approved_requests = FoodDonation.objects.filter(ngo=ngo, status='approved').count()
    available_food_count = FoodDonation.objects.filter(status='pending', ngo=None).count()
    
    context = {
        'my_requests_count': my_requests_count,
        'approved_requests': approved_requests,
        'available_food_count': available_food_count,
    }
    return render(request, 'ngo/dashboard.html', context)

@ngo_required
def view_available_food(request):
    # Show only pending food donations that haven't been requested/approved by any NGO yet
    food_list = FoodDonation.objects.filter(status='pending', ngo=None).order_by('-created_at')
    return render(request, 'ngo/view_available_food.html', {'food_list': food_list})

@ngo_required
def request_food(request, pk):
    food = get_object_or_404(FoodDonation, pk=pk, status='pending', ngo=None)
    food.ngo = request.user.ngo_profile
    # For now, requesting automatically marks it as "pending" for that NGO
    # The restaurant can then "approve" it (which we already have in their module)
    food.save()
    messages.success(request, f"Request sent for {food.food_name}!")
    return redirect('ngo_requests')

@ngo_required
def ngo_requests(request):
    requests = FoodDonation.objects.filter(ngo=request.user.ngo_profile).order_by('-updated_at')
    return render(request, 'ngo/my_requests.html', {'requests': requests})

@ngo_required
def cancel_request(request, pk):
    food = get_object_or_404(FoodDonation, pk=pk, ngo=request.user.ngo_profile)
    if food.status == 'pending':
        food.ngo = None
        food.save()
        messages.success(request, "Request cancelled.")
    else:
        messages.error(request, "Cannot cancel an already processed request.")
    return redirect('ngo_requests')

@ngo_required
def add_fund_request(request):
    if request.method == 'POST':
        form = FundRequestForm(request.POST)
        if form.is_valid():
            fund_req = form.save(commit=False)
            fund_req.ngo = request.user.ngo_profile
            fund_req.save()
            messages.success(request, "Fund request posted successfully!")
            return redirect('my_fund_requests')
    else:
        form = FundRequestForm()
    return render(request, 'ngo/add_fund_request.html', {'form': form})

@ngo_required
def my_fund_requests(request):
    fund_requests = FundRequest.objects.filter(ngo=request.user.ngo_profile).order_by('-created_at')
    return render(request, 'ngo/my_fund_requests.html', {'fund_requests': fund_requests})

@ngo_required
def all_fund_requests(request):
    fund_requests = FundRequest.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'ngo/all_fund_requests.html', {'fund_requests': fund_requests})

@ngo_required
def send_complaint(request):
    restaurants = Restaurant.objects.filter(is_approved=True)
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            # We can also handle restaurant-specific complaints by adding a field to Complaint model if needed
            # But for now we use the subject/message to specify
            complaint.save()
            messages.success(request, "Complaint submitted to admin.")
            return redirect('ngo_replies')
    else:
        form = ComplaintForm()
    return render(request, 'ngo/send_complaint.html', {'form': form, 'restaurants': restaurants})

@ngo_required
def ngo_replies(request):
    complaints = Complaint.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'ngo/view_replies.html', {'complaints': complaints})

@ngo_required
def view_profile(request):
    ngo = request.user.ngo_profile
    return render(request, 'ngo/view_profile.html', {'ngo': ngo})

@ngo_required
def edit_profile(request):
    user = request.user
    ngo = user.ngo_profile
    if request.method == 'POST':
        form = NGOProfileForm(request.POST, instance=ngo)
        if form.is_valid():
            user.phone = request.POST.get('phone')
            user.address = request.POST.get('address')
            user.email = request.POST.get('email')
            user.save()
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('ngo_profile')
    else:
        form = NGOProfileForm(instance=ngo)
    return render(request, 'ngo/edit_profile.html', {'form': form})

@ngo_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password updated!')
            return redirect('ngo_home')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'ngo/change_password.html', {'form': form})

@ngo_required
def send_feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            rating = feedback.rating
            messages.success(request, f"Thank you for your {rating}⭐ feedback! We appreciate your input.")
            return redirect('ngo_home')
    else:
        form = FeedbackForm()
    return render(request, 'ngo/send_feedback.html', {'form': form})

@ngo_required
def view_feedback_history(request):
    feedbacks = Feedback.objects.filter(user=request.user).order_by('-created_at')
    avg_rating = 0
    if feedbacks.exists():
        avg_rating = sum([f.rating for f in feedbacks]) / len(feedbacks)
    context = {
        'feedbacks': feedbacks,
        'avg_rating': round(avg_rating, 1),
    }
    return render(request, 'ngo/view_feedback_history.html', context)

