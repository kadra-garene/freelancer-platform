from django.urls import path
from . import views

urlpatterns = [
    path('client_dashboard/',views.client_dashboard, name='client_dashboard'),
    path('messages/', views.messages, name='messages'),
    path('payments/', views.payments, name='payments'),
    path('proposals/', views.client_proposals, name='client_proposals'),

]