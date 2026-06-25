from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Tables,Chairs,Sofas,Wardrobes
from django.db.models import Q
from django.contrib.auth.decorators import login_required

def sofas(request):
    all_products=Sofas.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Sofas.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)     
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Sofas.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))  
    if 't' in request.GET:
        trend=True
        all_products=Sofas.objects.filter(p_trending=1)      
    if 'offer' in request.GET:
        offer=True
        all_products=Sofas.objects.filter(p_offer=1)   
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)    
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Sofas.objects.filter(category=cat_form.lower())
    return render(request,'sofas.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def chairs(request):
    all_products=Chairs.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Chairs.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)     
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Chairs.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))  
    if 't' in request.GET:
        trend=True
        all_products=Chairs.objects.filter(p_trending=1)      
    if 'offer' in request.GET:
        offer=True
        all_products=Chairs.objects.filter(p_offer=1)   
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)    
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Chairs.objects.filter(category=cat_form.lower())
    return render(request,'chairs.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def wardrobes(request):
    all_products=Wardrobes.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Wardrobes.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)     
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Wardrobes.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))  
    if 't' in request.GET:
        trend=True
        all_products=Wardrobes.objects.filter(p_trending=1)      
    if 'offer' in request.GET:
        offer=True
        all_products=Wardrobes.objects.filter(p_offer=1)   
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)    
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Wardrobes.objects.filter(category=cat_form.lower())
    return render(request,'wardrobes.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def table(request):
    all_products=Tables.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Tables.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)     
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Tables.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))  
    if 't' in request.GET:
        trend=True
        all_products=Tables.objects.filter(p_trending=1)      
    if 'offer' in request.GET:
        offer=True
        all_products=Tables.objects.filter(p_offer=1)   
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)    
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Tables.objects.filter(category=cat_form.lower())
    return render(request,'table.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})







