from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

#Crear una vista que devuelva un mensaje de bienvenida
def index(request):
    return render(request,'home/index.html')
def about (request):
    return render(request,'home/about.html')
def contact (request):
    return render(request,'home/contact.html')
def galery (request):
    return render (request, 'home/galeria.html')