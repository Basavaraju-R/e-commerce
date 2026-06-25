from django.urls import path
from . import views

urlpatterns = [
    path('sofas/',views.sofas,name='sofas'),
    path('chairs/',views.chairs,name='chairs'),
    path('wardrobes/',views.wardrobes,name='wardrobes'),
    path('table/',views.table,name='table'), 
]



