from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import ExtendedUserCreationForm, RestaurantRegistrationForm, NGORegistrationForm, LoginForm
from .models import User, Restaurant, NGO

def index(request):
    return render(request, 'home/index.html')

def register_choice(request):
    return render(request, 'home/register_choice.html')

def register_restaurant(request):
    if request.method == 'POST':
        form = RestaurantRegistrationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                messages.success(request, 'Restaurant registered successfully! Please wait for admin approval.')
                return redirect('login_page')
            except Exception as e:
                messages.error(request, f'Registration failed: {str(e)}')
                return render(request, 'home/register_restaurant.html', {'form': form})
        else:
            # Form has validation errors, pass them to template
            return render(request, 'home/register_restaurant.html', {'form': form})
    else:
        form = RestaurantRegistrationForm()
    return render(request, 'home/register_restaurant.html', {'form': form})

def register_ngo(request):
    if request.method == 'POST':
        form = NGORegistrationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                messages.success(request, 'NGO registered successfully! Please wait for admin approval.')
                return redirect('login_page')
            except Exception as e:
                messages.error(request, f'Registration failed: {str(e)}')
                return render(request, 'home/register_ngo.html', {'form': form})
        else:
            # Form has validation errors, pass them to template
            return render(request, 'home/register_ngo.html', {'form': form})
    else:
        form = NGORegistrationForm()
    return render(request, 'home/register_ngo.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                if user.user_type == 'admin':
                    return redirect('admin_home')
                elif user.user_type == 'restaurant':
                    return redirect('restaurant_home')
                elif user.user_type == 'ngo':
                    return redirect('ngo_home')
            else:
                messages.error(request, 'Invalid username or password')
    else:
        form = LoginForm()
    return render(request, 'home/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('index')

# Placeholders for other modules (to be implemented)
def restaurant_home(request):
    return render(request, 'restaurant/home.html')

def ngo_home(request):
    return render(request, 'ngo/home.html')
