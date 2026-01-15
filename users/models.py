from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = 'customer', 'Haridor'
        ADMIN = 'admin', 'Admin'
    role = models.CharField(max_length=100, choices=Role.choices, default=Role.CUSTOMER)
    email = models.CharField(max_length=50)
    password = models.CharField(max_length=100)

    
    def str(self):
        return self.username