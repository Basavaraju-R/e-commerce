from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Products,CartModel
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def home(request):
    home_data='Explore Your One-Stop-Shop For All Your Requirements. Shop Online Today! Enhance Your Shopping Experience With Our Personalised Recommendations.'
    return render(request,'home.html',{'home_data':home_data})

def electronics(request):
    electronics_data='this is electronics template'
    return render(request,'electronics.html',{'electronics_data':electronics})

def sports(request):
    sports_data='this is sports template'
    return render(request,'sports.html',{'sports_data':sports})

def fashion(request):
    fashion_data='this is fashion template'
    return render(request,'fashion.html',{'fashion_data':fashion})

def furniture(request):
    furniture_data='this is furniture template'
    return render(request,'furniture.html',{'furniture_data':furniture})







@login_required(login_url='login_')
def cart(request):
    cart_nav=True
    cart_data=CartModel.objects.filter(host=request.user)
    Totalpay=0
    for i in cart_data:
        Totalpay+=i.totalamount
    messages.add_message(request,messages.SUCCESS,'LOGIN SUCCESSFULLY DONE!')
    return render(request,'cart.html',{'cart_nav':cart_nav,'cart_data':cart_data,'Totalpay':Totalpay})

def addtocart(request,pk):   
    product=Products.objects.get(id=pk)   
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
    
def removecartitem(request,pk):   
    item=CartModel.objects.get(id=pk)
    item.delete()
    return redirect('cart')

@login_required(login_url='login_')
def details(request,id):
    cart_item = CartModel.objects.filter(id=id).first() 
    return render(request,'details.html',{'cart_item':cart_item})

def checkout(request):
    return render(request, 'checkout.html')

def placeorder(request):
    return render(request, 'placeorder.html')

def track(request):
    return render(request, 'track.html')








