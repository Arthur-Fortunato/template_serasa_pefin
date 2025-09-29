from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('create/', views.serasa_webhook_criacao),
    path('delete/', views.serasa_webhook_delete)
]
