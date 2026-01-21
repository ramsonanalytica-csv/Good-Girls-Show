from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.contrib import messages
from .models import Products, Products_cat

# Create your views here.

def index(request):
    Product_list = Products.objects.all()
    Product_cat = Products_cat.objects.all()
    context = {
         'Products': Product_list,
         'Products_cat': Product_cat
    }

    return render(request, 'index.html', context )

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(email=email).exists():
            messages.info(request, 'Email Already Used')
            return redirect ('register')
        elif User.objects.filter(username=username).exists():
            messages.info(request, 'Username Already Used')
            return redirect ('register')
        else:
            user = User.objects.create_user (username=username, email=email, password=password)
            user.save();
            return redirect ('login')
    else:
        return render(request, 'register.html')

def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        user = auth.authenticate (username=username, email=email, password=password)

        if user is not None:
            auth.login (request, user)
            return redirect ('/')
        else:
            messages.info (request, 'Wrong Credentials')
            return redirect ('login')
    else:
        return render (request, 'login.html')

def logout(request):
    auth.logout(request)
    return redirect ('/')
    
def about(request):
    return render (request, 'about.html')
def coins(request):
    return render (request, 'coins.html')
def services(request):
    return render (request, 'services.html')
def contact(request):
    return render (request, 'contact.html')