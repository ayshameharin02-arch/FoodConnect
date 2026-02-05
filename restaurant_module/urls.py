from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.restaurant_home, name='restaurant_home'),
    path('add-food/', views.add_remaining_food, name='add_remaining_food'),
    path('view-food/', views.view_remaining_food, name='view_remaining_food'),
    path('edit-food/<int:pk>/', views.edit_remaining_food, name='edit_remaining_food'),
    path('delete-food/<int:pk>/', views.delete_remaining_food, name='delete_remaining_food'),
    path('requests/', views.view_food_request, name='view_food_request'),
    path('requests/accepted/', views.view_food_accept_request, name='view_food_accept_request'),
    path('requests/rejected/', views.view_food_reject_request, name='view_food_reject_request'),
    path('requests/approve/<int:pk>/', views.approve_food_request, name='approve_food_request'),
    path('requests/reject/<int:pk>/', views.reject_food_request, name='reject_food_request'),
    path('profile/', views.view_profile, name='view_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('change-password/', views.change_password, name='restaurant_change_password'),
    path('complaints/send/', views.send_complaint, name='send_complaint'),
    path('complaints/replies/', views.view_reply, name='view_reply'),
    path('feedback/send/', views.send_feedback, name='send_feedback'),
    path('feedback/history/', views.view_feedback_history, name='view_feedback_history'),
]
