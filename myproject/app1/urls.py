from django.urls import path
from app1 import views
 
urlpatterns = [
    path('',views.home,name='home'),
    path('electronics/',views.electronics,name='electronics'),
    path('sports/',views.sports,name='sports'),
    path('fashion/',views.fashion,name='fashion'),
    path('furniture/',views.furniture,name='furniture'),
    path('addtocart/<int:pk>',views.addtocart,name='addtocart'),
    path('cart',views.cart,name='cart'),
    path('removecartitem/<int:pk>',views.removecartitem,name='removecartitem'),  
    path('details/<int:id>',views.details,name='details'),     
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/<int:id>',views.checkout,name='checkout'), 
    path('placeorder/', views.placeorder, name='placeorder'), 
    path('track/', views.track, name='track'), 
]




