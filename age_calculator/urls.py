from django.contrib import admin
from django.urls import path, include
from age_calculator import views

urlpatterns = [
    path('',views.age_calculator,name= "age_calculator"), 
]