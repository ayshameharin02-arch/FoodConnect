from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.ngo_home, name='ngo_home'),
    path('available-food/', views.view_available_food, name='view_available_food'),
    path('request-food/<int:pk>/', views.request_food, name='request_food'),
    path('my-requests/', views.ngo_requests, name='ngo_requests'),
    path('cancel-request/<int:pk>/', views.cancel_request, name='cancel_request'),
    path('fund-requests/add/', views.add_fund_request, name='add_fund_request'),
    path('fund-requests/my/', views.my_fund_requests, name='my_fund_requests'),
    path('fund-requests/all/', views.all_fund_requests, name='all_fund_requests'),
    path('complaints/send/', views.send_complaint, name='ngo_send_complaint'),
    path('complaints/replies/', views.ngo_replies, name='ngo_replies'),
    path('feedback/send/', views.send_feedback, name='ngo_send_feedback'),
    path('feedback/history/', views.view_feedback_history, name='ngo_view_feedback_history'),
    path('profile/', views.view_profile, name='ngo_profile'),
    path('profile/edit/', views.edit_profile, name='ngo_edit_profile'),
    path('change-password/', views.change_password, name='ngo_change_password'),
]
