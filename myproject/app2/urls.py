from django.urls import path
from . import views

urlpatterns = [
    path('mobile/',views.mobile,name='mobile'),
    path('laptop/',views.laptop,name='laptop'),
    path('smartwatch/',views.smartwatch,name='smartwatch'),
    path('appliances/',views.appliances,name='appliances'), 
    path('addtocart_mobile/<int:pk>',views.addtocart_mobile,name='addtocart_mobile'),
    path('addtocart_laptop/<int:pk>',views.addtocart_laptop,name='addtocart_laptop'),
    


]















