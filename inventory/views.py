from django.shortcuts import render


# Create your views here.

def index(request):
    return render(request, 'inventory/layout.html') 

def login_user(request):
    return render(request, 'inventory/login.html')

def register_user(request):
    return render(request, 'inventory/register.html')
    
