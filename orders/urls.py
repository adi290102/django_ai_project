from django.contrib import admin
from django.urls import path,include
from django.shortcuts import redirect
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.order_list,name='orders_list'),
    path('<int:order_id>/',views.order_detail,name='order_detail'),
    
]