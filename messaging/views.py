from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponseForbidden
from home.models import User, Restaurant, NGO
from .models import Conversation, Message
from .forms import MessageForm

@login_required
def conversations_list(request):
    """Display list of conversations only for the currently logged-in user"""
    user = request.user
    
    # Filter conversations where the current user is involved
    if user.user_type == 'restaurant':
        try:
            restaurant = Restaurant.objects.get(user=user)
            conversations = Conversation.objects.filter(restaurant=restaurant).order_by('-updated_at')
        except Restaurant.DoesNotExist:
            conversations = Conversation.objects.none()
    elif user.user_type == 'ngo':
        try:
            ngo = NGO.objects.get(user=user)
            conversations = Conversation.objects.filter(ngo=ngo).order_by('-updated_at')
        except NGO.DoesNotExist:
            conversations = Conversation.objects.none()
    else:
        conversations = Conversation.objects.none()
    
    context = {
        'conversations': conversations,
        'user_type': user.user_type,
    }
    return render(request, 'messaging/conversations_list.html', context)


@login_required
def conversation_detail(request, conversation_id):
    """Display a specific conversation with messages"""
    conversation = get_object_or_404(Conversation, id=conversation_id)
    user = request.user
    
    # Check if user is part of this conversation
    if user != conversation.restaurant.user and user != conversation.ngo.user:
        return HttpResponseForbidden("You don't have permission to view this conversation.")
    
    # Mark messages as read
    if user == conversation.restaurant.user:
        Message.objects.filter(conversation=conversation, sender=conversation.ngo.user, is_read=False).update(is_read=True)
    else:
        Message.objects.filter(conversation=conversation, sender=conversation.restaurant.user, is_read=False).update(is_read=True)
    
    messages = conversation.messages.all()
    form = MessageForm()
    
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.conversation = conversation
            message.sender = user
            message.save()
            return redirect('conversation_detail', conversation_id=conversation_id)
    
    context = {
        'conversation': conversation,
        'messages': messages,
        'form': form,
        'other_user': conversation.get_other_user(user),
        'user_type': user.user_type,
    }
    return render(request, 'messaging/conversation_detail.html', context)


@login_required
def start_conversation(request, target_user_id):
    """Start a new conversation with a restaurant or NGO"""
    user = request.user
    target_user = get_object_or_404(User, id=target_user_id)
    
    # Prevent messaging yourself
    if user == target_user:
        return redirect('conversations_list')
    
    # Validate that one is restaurant and one is NGO
    if not ((user.user_type == 'restaurant' and target_user.user_type == 'ngo') or 
            (user.user_type == 'ngo' and target_user.user_type == 'restaurant')):
        return HttpResponseForbidden("You can only message between restaurants and NGOs.")
    
    # Get or create conversation
    if user.user_type == 'restaurant':
        restaurant = Restaurant.objects.get(user=user)
        ngo = NGO.objects.get(user=target_user)
    else:
        ngo = NGO.objects.get(user=user)
        restaurant = Restaurant.objects.get(user=target_user)
    
    conversation, created = Conversation.objects.get_or_create(
        restaurant=restaurant,
        ngo=ngo
    )
    
    return redirect('conversation_detail', conversation_id=conversation.id)


@login_required
def unread_messages_count(request):
    """Get count of unread messages for the current user"""
    user = request.user
    
    if user.user_type == 'restaurant':
        conversations = Conversation.objects.filter(restaurant__user=user)
    elif user.user_type == 'ngo':
        conversations = Conversation.objects.filter(ngo__user=user)
    else:
        return {'unread_count': 0}
    
    unread_count = Message.objects.filter(
        conversation__in=conversations,
        is_read=False
    ).exclude(sender=user).count()
    
    return {'unread_count': unread_count}
