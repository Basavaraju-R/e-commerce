from django.urls import path
from . import views

urlpatterns = [
    path('skincare/',views.skincare,name='skincare'),
    path('haircare/',views.haircare,name='haircare'),
    path('creams/',views.creams,name='creams'),
    path('essentials/',views.essentials,name='essentials'), 
]