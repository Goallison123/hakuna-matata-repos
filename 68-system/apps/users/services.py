from .models import User
from rest_framework_simplejwt.tokens import RefreshToken
import random

def create_user(*, schoold_id, role: str, password: str = "68system") -> User:
    user = User.objects.create_user(
        username=schoold_id,
        school_id=schoold_id,
        role=role,
    )
    user.set_password(password)
    user.save()
    return user

def get_tokens_for_user(user: User) -> dict:
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
        'school_id': user.school_id,
        'role': user.role,
    }

def login_by_school_id(*, school_id: str, password: str) -> dict:
    user = User.objects.filter(school_id=school_id).first()
    if not user or not user.check_password(password):
        raise ValueError("Invalid school_id or password")
    return get_tokens_for_user(user)