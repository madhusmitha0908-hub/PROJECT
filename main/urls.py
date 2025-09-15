from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('services/family/', views.family_detail, name='family_detail'),
    path('services/health/', views.health_detail, name='health_detail'),
    path('services/business/', views.business_detail, name='business_detail'),
    path('services/vehicle/', views.vehicle_detail, name='vehicle_detail'),
    path('services/travel/', views.travel_detail, name='travel_detail'),
    path('services/home/', views.home_detail, name='home_detail'),

]