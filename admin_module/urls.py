from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.admin_home, name='admin_home'),
    path('change-password/', views.change_password, name='admin_change_password'),
    path('restaurants/', views.view_restaurants, name='view_restaurants'),
    path('restaurants/approve/<int:pk>/', views.approve_restaurant, name='approve_restaurant'),
    path('ngos/', views.view_ngos, name='view_ngos'),
    path('ngos/approve/<int:pk>/', views.approve_ngo, name='approve_ngo'),
    path('complaints/', views.view_complaints, name='view_complaints'),
    path('complaints/reply/<int:pk>/', views.reply_complaint, name='reply_complaint'),
    path('feedback/', views.view_feedback, name='view_feedback'),
    path('donations/all/', views.view_donated_restaurant, name='view_donations_all'),
    path('donations/approved/', views.view_food_approved_ngo, name='view_donations_approved'),
    path('donations/rejected/', views.view_food_rejected_ngo, name='view_donations_rejected'),
]
