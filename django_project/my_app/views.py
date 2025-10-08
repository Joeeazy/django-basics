from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("Hello World")

def about(request):
    return HttpResponse("About me and django")

def greet(request, first_name):
    return HttpResponse(f"Hello {first_name}")

def count(request, number1, number2):
    return HttpResponse(f"Your lucky number is {number1 + number2}")
