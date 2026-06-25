from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from app1.models import CartModel
from django.contrib import messages

def login_(request):
    login_nav=True
    if request.method=='POST':
        username_data=request.POST['username']
        password_data=request.POST['password']
        u=authenticate(username=username_data,password=password_data)
        if u is not None:
            login(request,u)
            return redirect('home')
        else:
            messages.add_message(request,messages.ERROR, 'login failed !')
            return redirect('login_')
    return render(request,'login_.html',{'login_nav':login_nav})

def register_(request):
    login_nav=True
    if request.method == 'POST':
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        email=request.POST['email']
        username=request.POST['username']
        password=request.POST['password']        
        try:
            u=User.objects.get(username=username)
            messages.add_message(request,messages.WARNING, ' USERNAME ALREADY TAKEN!')     
        except:
            u=User.objects.create(first_name=firstname,last_name=lastname,email=email,username=username)
            u.set_password(password)
            u.save()
            return redirect('login_')        
    return render(request,'register_.html')

def logout_(request):
    logout(request) 
    return redirect('login_')

def profile(request):
    return render(request,'profile.html')

def change(request):
    if request.method=='POST':
        np=request.POST['password']
        print(np)
        user=User.objects.get(username=request.user)
        user.set_password(np)
        user.save()
        return redirect('login_')
    return render(request,'change.html')

def account(request):
    account="this is homepage for account"
    return render(request,'account.html',{'account_data':account})

def update(request):
    update="this is homepage for update"
    return render(request,'update.html',{'update_data':update})

