from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register_choice, name='register_choice'),
    path('register/restaurant/', views.register_restaurant, name='register_restaurant'),
    path('register/ngo/', views.register_ngo, name='register_ngo'),
    path('login/', views.login_view, name='login_page'),
    path('logout/', views.logout_view, name='logout'),
    path('restaurant/home/', views.restaurant_home, name='restaurant_home'),
    path('ngo/home/', views.ngo_home, name='ngo_home'),
]
