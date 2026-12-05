from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    Role_CHOICES = (
        ('customer', 'Customer'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=Role_CHOICES, default='customer')

    def is_admin(self):
        return self.role == 'admin' or self.is_superuser