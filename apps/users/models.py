from django.contrib.auth.models import AbstractUser
from django.db import models

class Users(AbstractUser):
    phone = models.CharField(max_length=15, unique=True)
    birthday = models.DateField(null=True, blank=True)

