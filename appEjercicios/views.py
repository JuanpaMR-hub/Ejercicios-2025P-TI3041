from django.shortcuts import render

# Create your views here.

def main(request):
    return render(request,"main.html")

def ejercicio1(request):
    return render(request,'ejercicio1-blog.html')

def ejercicio1_detalle(request):
    return render(request,"ejercicio1-detalleBlog.html")


def ejercicio2(request):
    return render(request,'ejercicio2.html')


def ejercicio3(request):
    return render(request,'ejercicio3.html')


def ejercicio4(request):
    return render(request,'ejercicio4.html')