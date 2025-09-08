from django.db import models

class User(models.Model):
    ROLE_CHOICES = [
        ('recycler', 'Recycler'),
        ('buyer', 'Buyer'),
        ('vendor', 'Vendor'),
    ]

    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254, unique=True)
    profile_picture = models.URLField(max_length=100, blank=True, null=True)
    role_choice = models.CharField(max_length=10, choices=ROLE_CHOICES)
    till_number = models.CharField(max_length=20, blank=True, null=True) 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
