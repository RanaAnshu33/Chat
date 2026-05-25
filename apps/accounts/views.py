import re

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    users = User.objects.all()
    return render(request, "accounts/accounts.html", {"users": users})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST.get('emailid')  
        try:
            user_obj = User.objects.get(username=username)
        except User.DoesNotExist:
            return render(request, 'accounts/login.html', {
                'invalid': "Invalid Username or Password"
            })
        user = authenticate(request, username = username, password = password ,email=email)  
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'accounts/login.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        password1 = request.POST['password1']
        email = request.POST.get('emailid') 
        if " " in username:
            return render(request, 'accounts/register.html', {'invalid': "Username must not contain spaces"})
        
        if not re.match(r"^[A-Za-z0-9_#@!$]+$", username):
            return render(request, 'accounts/register.html', {'invalid': "Username can contain only letters, numbers and underscore"})
        
        if not re.match(r'^[A-Z](?=.*\d)[A-Za-z0-9]{5,}$', password):
            return render(request,'accounts/register.html',{'invalid': "Password must start with a capital letter, contain at least one number, and have no spaces or special characters."})
        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/register.html', {'invalid': "Username already exists"})

        if User.objects.filter(email=email).exists():
            return render(request, 'accounts/register.html', {'invalid': "Email already in use"})

        if password != password1:
            return render(request, 'accounts/register.html', {'invalid': "Passwords do not match"})
 
        User.objects.create_user(
            username = username,
            password = password,
            email = email  
        )
        return redirect('home')
    return render(request, 'accounts/register.html')

def user_logout(request):
    logout(request)
    return redirect('home')

def searched(request):
    query = request.GET.get('query')
    users = User.objects.filter(username__icontains = query)
    return render(request, "accounts/accounts.html", {"users": users})

@login_required
def delete_own_account(request):
    if request.method == 'POST':
        user = request.user
        logout(request)        # pehle logout karo
        user.delete()          # phir account delete
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=405)