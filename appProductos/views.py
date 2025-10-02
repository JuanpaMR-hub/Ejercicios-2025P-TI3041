from django.shortcuts import render

def ejercicio1(request):
    return render(request,'productos/home.html')
