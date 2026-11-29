import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    user_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False )
    registration_no = models.IntegerField(unique=True)

    USERNAME_FIELD = 'registration_no'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.registration_no