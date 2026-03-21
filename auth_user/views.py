from django.shortcuts import render
from django.contrib.auth.views import LogoutView, LoginView
# Create your views here.

class UserLogoutView(LogoutView):
    next_page = "task-list"

class UserLoginView(LoginView):
    template_name = "auth_user/login.html"
    
