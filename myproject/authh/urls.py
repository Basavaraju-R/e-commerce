from django.urls import path
from . import views

urlpatterns = [
    path('login_',views.login_,name='login_'),
    path('register_',views.register_,name='register_'),
    path('logout_',views.logout_,name='logout_'),
    path('profile',views.profile,name='profile'),
    path('change',views.change,name='change'),
    path('account',views.account,name='account'),
    path('update',views.update,name='update'),
]
