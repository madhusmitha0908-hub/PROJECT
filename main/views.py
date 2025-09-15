
from django.shortcuts import render


def home(request):
    return render(request, 'main/index.html')

def services(request):
    return render(request, 'main/services.html')

def about(request):
    return render(request, 'main/about.html')

def contact(request):
    return render(request, 'main/contact.html')

def family_detail(request):
    return render(request, 'main/family_detail.html')

def health_detail(request):
    return render(request, 'main/health_detail.html')

def business_detail(request):
    return render(request, 'main/business_detail.html')

def vehicle_detail(request):
    return render(request, 'main/vehicle_detail.html')

def travel_detail(request):
    return render(request, 'main/travel_detail.html')

def home_detail(request):
    return render(request, 'main/home_detail.html')