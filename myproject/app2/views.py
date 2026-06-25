
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Mobile,Smartwatch,Laptop,Appliances
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from app1.models import CartModel


def mobile(request):
    all_products=Mobile.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Mobile.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Mobile.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Mobile.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Mobile.objects.filter(p_offer=1)
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Mobile.objects.filter(category=cat_form.lower())   
    return render(request,'mobile.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def smartwatch(request):
    all_products=Smartwatch.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Smartwatch.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Smartwatch.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Smartwatch.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Smartwatch.objects.filter(p_offer=1)
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Smartwatch.objects.filter(category=cat_form.lower())   
    return render(request,'smartwatch.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})

def laptop(request):
    all_products=Laptop.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Laptop.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Laptop.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Laptop.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Laptop.objects.filter(p_offer=1)
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Laptop.objects.filter(category=cat_form.lower())   
    return render(request,'laptop.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})
 
def appliances(request):
    all_products=Appliances.objects.all()
    trend=False
    offer=False
    if request.method == 'POST':
        category=request.POST['category']
        name=request.POST['name']
        desc=request.POST['desc']
        price=request.POST['price']
        pimg=request.FILES['pimg']       
        Appliances.objects.create(category=category,name=name,desc=desc,price=price,p_images=pimg)
    if 'q' in request.GET:
        q=request.GET['q']
        print(q)
        all_products=Appliances.objects.filter(Q(name__icontains=q)|Q(desc__icontains=q)|Q(category__icontains=q))
    if 't' in request.GET:
        trend=True
        all_products=Appliances.objects.filter(p_trending=1)
    if 'offer' in request.GET:
        offer=True
        all_products=Appliances.objects.filter(p_offer=1)
    cat=[]
    for i in all_products:
        if i.category not in cat:
            cat+=[i.category]   
    print(cat)
    if 'cat_form' in request.GET:
        cat_form=request.GET['cat_form']
        print(cat_form.lower())
        all_products=Appliances.objects.filter(category=cat_form.lower())   
    return render(request,'appliances.html',{'all_products':all_products,'trending':trend,'offer':offer,'cat':cat})




def addtocart_mobile(request,pk): 
    product=Mobile.objects.get(id=pk)   
    try:
        cart_item=CartModel.objects.get(name=product.name)
        cart_item.quantity+=1
        cart_item.totalamount+=product.price
        cart_item.save()
        return redirect('cart')
    except:
        CartModel.objects.create( 
        name=product.name,
        category=product.category,
        desc=product.desc,
        price=product.price,
        totalamount=product.price,
        host=request.user
        )
        return redirect('cart')

def addtocart_smartwatch(request,pk): 
    product=Smartwatch.objects.get(id=pk)   
    try:
        cart_item=CartModel.objects.get(name=product.name)
        cart_item.quantity+=1
        cart_item.totalamount+=product.price
        cart_item.save()
        return redirect('cart')
    except:
        CartModel.objects.create( 
        name=product.name,
        category=product.category,
        desc=product.desc,
        price=product.price,
        totalamount=product.price,
        host=request.user
        )
        return redirect('cart')
    
def addtocart_laptop(request,pk): 
    product=Laptop.objects.get(id=pk)   
    try:
        cart_item=CartModel.objects.get(name=product.name)
        cart_item.quantity+=1
        cart_item.totalamount+=product.price
        cart_item.save()
        return redirect('cart')
    except:
        CartModel.objects.create( 
        name=product.name,
        category=product.category,
        desc=product.desc,
        price=product.price,
        totalamount=product.price,
        host=request.user
        )
        return redirect('cart')



def addtocart_appliances(request,pk): 
    product=Appliances.objects.get(id=pk)   
    try:
        cart_item=CartModel.objects.get(name=product.name)
        cart_item.quantity+=1
        cart_item.totalamount+=product.price
        cart_item.save()
        return redirect('cart')
    except:
        CartModel.objects.create( 
        name=product.name,
        category=product.category,
        desc=product.desc,
        price=product.price,
        totalamount=product.price,
        host=request.user
        )
        return redirect('cart')




























