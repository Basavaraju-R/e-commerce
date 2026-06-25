from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Yoga,Outdoor,Indoor,Cycling
from django.db.models import Q
from django.contrib.auth.decorators import login_required

def cycling(request):
    all_products=Cycling.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Cycling.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Cycling.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Cycling.objects.filter(p_trending=1)       
    if 'offer' in request.GET:
        offer=True
        all_products=Cycling.objects.filter(p_offer=1)   
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Cycling.objects.filter(category=cat_form.lower())
    return render(request,'cycling.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def indoor(request):
    all_products=Indoor.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Indoor.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Indoor.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Indoor.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Indoor.objects.filter(p_offer=1)
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Indoor.objects.filter(category=cat_form.lower())
    return render(request,'indoor.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def outdoor(request):
    all_products=Outdoor.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Outdoor.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Outdoor.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Outdoor.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Outdoor.objects.filter(p_offer=1)
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Outdoor.objects.filter(category=cat_form.lower())
    return render(request,'outdoor.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def yoga(request):
    all_products=Yoga.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Yoga.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Yoga.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Yoga.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Yoga.objects.filter(p_offer=1)
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Yoga.objects.filter(category=cat_form.lower())
    return render(request,'yoga.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

