from django.urls import path
from .views import MeView, LoginView, GetUsersView

urlpatterns = [
    path('login/', LoginView.as_view()),
    path('me/', MeView.as_view()),
    path('users/', GetUsersView.as_view()),
]