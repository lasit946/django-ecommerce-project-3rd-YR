# Create your views here.
from django.shortcuts import render

def home(request):
    return render(request, 'main/home.html')

def products(request):
    return render(request, 'main/products.html')

def contact(request):
    return render(request, 'main/contact.html')