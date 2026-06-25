from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Cream,Skincare,Haircare,Essentials
from django.db.models import Q
from django.contrib.auth.decorators import login_required

def skincare(request):
    all_products=Skincare.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Skincare.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)    
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Skincare.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Skincare.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Skincare.objects.filter(p_offer=1)  
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)  
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Skincare.objects.filter(category=cat_form.lower())  
    return render(request,'skincare.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def haircare(request):
    all_products=Haircare.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Haircare.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)    
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Haircare.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Haircare.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Haircare.objects.filter(p_offer=1)  
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)  
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Haircare.objects.filter(category=cat_form.lower())  
    return render(request,'haircare.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def essentials(request):
    all_products=Essentials.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Essentials.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)    
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Essentials.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Essentials.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Essentials.objects.filter(p_offer=1)  
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)  
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Essentials.objects.filter(category=cat_form.lower())  
    return render(request,'essentials.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def creams(request):
    all_products=Cream.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Cream.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)    
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Cream.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Cream.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Cream.objects.filter(p_offer=1)  
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)  
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Cream.objects.filter(category=cat_form.lower())  
    return render(request,'creams.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

