from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home.html'),
    # path('sign/', views.sign, name='sign.html'),
    # path('login/', views.login, name='login.html'),
    # path('customer/', views.customer_list, name='customer_list.html'),
]