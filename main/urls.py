from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register', views.register, name='register'),
    path('login', views.login, name='login'),
    path('about', views.about, name='about'),
    path('coins', views.coins, name='coins'),
    path('logout', views.logout, name='logout'),
    path('services', views.services, name='services'),
    path('contact', views.contact, name='contact'),
]