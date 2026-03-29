from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from auth_app.models import *

def register_page(request):
    if request.method == 'POST':
        firstname = request.POST.get('firstname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        user_type = request.POST.get('user_type')

        if password == confirm_password:
            AuthUserInfoModel.objects.create_user(
                username = username,
                first_name = firstname,
                email = email,
                password = password,
                user_type = user_type,
            )
            return redirect('login_page')

    return render(request, 'register.html')


def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username, password = password)

        if user:
            login(request, user)
            return redirect('home_page')
        else:
            print('Invalid Loging')

    return render(request, 'login.html')

@login_required
def home_page(request):

    return render(request, 'home.html')

@login_required
def logout_page(request):
    logout(request)

    return redirect('login_page')