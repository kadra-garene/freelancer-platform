from django.shortcuts import render, redirect
from .models import User
from django.contrib.auth import login
from django.contrib import messages

# Create your views here.
def register(request):
    if request.method == 'POST': 

        return redirect('client/dashboard')
    
    return render(request, 'core/register.html')
def sign_up(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        role = request.POST.get('role')
        password = request.POST.get('password')

        # Check if username already exists (case insensitive)
        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, "Username is already taken, please choose another.")
            return render(request, 'core/sign-up.html')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            role=role,
            password=password
        )

        login(request, user)
        messages.success(request, "You are successfully registered!")

        # Redirect based on role
        if role == 'freelancer':
            return redirect('freelancer/freelancer_dashboard')  # your freelancer dashboard URL name
        elif role == 'client':
            return redirect('client_dashboard')  # your client dashboard URL name
        else:
            return redirect('home')  # fallback if role is missing or unknown

    return render(request, 'core/sign-up.html')


from django.contrib.auth import authenticate, login

def sign_in(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Redirect based on role
            if user.role == 'client':
                return redirect('client/client_dashboard')
            elif user.role == 'freelancer':
                return redirect('freelancer/freelancer_dashboard')
            else:
                return redirect('home')  # fallback if role is missing
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'core/sign-in.html')


def home_page(request):
    return render(request,'core/home.html')
