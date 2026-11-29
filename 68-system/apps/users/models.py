from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [("teacher", "Teacher"), ("student", "Student")]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    school_id = models.CharField(max_length=20, unique=True) # e.g. 68-1234
    school_name = models.CharField(max_length=100, blank=True)

    USERNAME_FIELD = "school_id"
    REQUIRED_FIELDS = ["username"]