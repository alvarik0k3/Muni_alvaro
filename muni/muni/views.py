from django.shortcuts import render
from django.contrib.auth import authenticate

def home_view(request):
    context= {
        'user': request.user.is_authenticated,
        'nombre': request.user,
    }
    
    return render(request,'muni/home.html',context)
