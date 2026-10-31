from django.contrib.auth import authenticate
from django.contrib.auth.hashers import make_password
from .tokens import get_tokens_for_user
from .models import User
from rest_framework_simplejwt.tokens import RefreshToken


def register_user(registration_no, username, password):
    user = User.objects.create(
        registration_no=registration_no,
        username=username,
        password=make_password(password)
    )

    tokens = get_tokens_for_user(user)
    return {
            "user": user,
            "access": tokens['access'],
            "refresh": tokens['refresh']
        }


def login_user(registration_no, password):
    try:
        user = User.objects.get(registration_no=registration_no)
    except User.DoesNotExist:
        raise ValueError("User not found")

    user = authenticate(registration_no=registration_no, password=password)
    if not User:
        raise ValueError("Wrong password")

    tokens = get_tokens_for_user(user)
    return {
        "user": user,
        "access": tokens['access'],
        "refresh": tokens['refresh']
    }



def logout_user(refresh):
    token = RefreshToken(refresh)
    token.blacklist()