from django.db import models
from django.utils import timezone
from home.models import User, Restaurant, NGO

class Conversation(models.Model):
    """Model for managing conversations between restaurants and NGOs"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='conversations_as_restaurant')
    ngo = models.ForeignKey(NGO, on_delete=models.CASCADE, related_name='conversations_as_ngo')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('restaurant', 'ngo')
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"Conversation between {self.restaurant.restaurant_name} and {self.ngo.ngo_name}"
    
    def get_other_user(self, user):
        """Get the other user in the conversation"""
        if user == self.restaurant.user:
            return self.ngo.user
        return self.restaurant.user


class Message(models.Model):
    """Model for individual messages in a conversation"""
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Message from {self.sender.username} at {self.created_at}"
