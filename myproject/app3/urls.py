from django.urls import path
from . import views

urlpatterns = [
    path('cycling/',views.cycling,name='cycling'),
    path('indoor/',views.indoor,name='indoor'),
    path('outdoor/',views.outdoor,name='outdoor'),
    path('yoga/',views.yoga,name='yoga'),
]