from django.urls import path
from . import views

urlpatterns = [
    path('messages/', views.conversations_list, name='conversations_list'),
    path('messages/<int:conversation_id>/', views.conversation_detail, name='conversation_detail'),
    path('messages/start/<int:target_user_id>/', views.start_conversation, name='start_conversation'),
]
