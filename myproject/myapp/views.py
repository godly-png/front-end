from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

def register_view(request):
    if request.method == 'POST':
        FullName = request.POST.get('FullName', '').strip()
        email = request.POST.get('email', '').strip()
        PhoneNumber = request.POST.get('PhoneNumber', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        # Check required fields
        if not FullName or not email or not PhoneNumber or not password or not confirm_password:
            messages.error(request, 'All fields are required')
        # Check password match
        elif password != confirm_password:
            messages.error(request, 'Passwords do not match')
        # Check if username exists
        elif User.objects.filter(username=FullName).exists():
            messages.error(request, 'Username already exists')
        # Check if email exists
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
        else:
            # Create user
            user = User.objects.create_user(username=FullName, email=email, password=password)
            # Optional: save phone number in a profile model if needed
            user.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login_view')

    return render(request, 'reg.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('FullName', '').strip()  # use username
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')



def home(request):
    # Just render the home page (no login required)
    return render(request, 'home.html')
