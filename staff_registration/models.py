from django.db import models
from django.contrib.auth.models import User

class Staff(models.Model):
    # Link each customer to a Django User
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="customer_profile")

    # Extra fields for your department store system
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)  # enforce unique email
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    ROLE_CHOICES = [ ("admin", "Admin"),
                     ("staff", "Staff"), 
                     ] 
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="Staff")
    
    def __str__(self):
        return f"{self.name} ({self.user.username})"
