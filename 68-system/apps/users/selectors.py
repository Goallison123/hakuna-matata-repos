from .models import User

def get_user_by_school_id(school_id: str):
    return User.objects.filter(school_id=school_id).first()

def get_all_users():
    return User.objects.all()