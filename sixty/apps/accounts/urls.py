from django.urls import path
from .views import LoginView, RegisterView, LogoutView

urlpatterns = [
    path('login/', LoginView.as_view(), name="Login"),
    path('register/', RegisterView.as_view(), name="Register"),
    path('logout/', LogoutView.as_view(), name="Logout"),
]