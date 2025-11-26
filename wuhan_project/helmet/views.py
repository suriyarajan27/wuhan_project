from django.shortcuts import render, redirect
from django.conf import urls
# Create your views here.

def home(request):
    return render(request, 'home.html')

# def sign(request):
#     return render(request, 'sign.html')
#
# def login(request):
#     return render(request, 'login.html')
#
# def customer_list(request):
#     return render(request, 'customer_list.html')