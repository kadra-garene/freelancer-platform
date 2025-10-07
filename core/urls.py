from django.urls import path
from . import views

urlpatterns = [
     path('', views.register, name='register'),
     path('sign-up', views.sign_up, name='sign-up'),
     path('sign-in',views.sign_in, name="sign_in" ),
     path('home' , views.home_page, name='home'),
     
 ]
 