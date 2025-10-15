from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from .forms import CrearPerfil, PerfilForm

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        print(request.session)
        return redirect('/login/')
    
    return render(request,'registrar/logout.html')
    



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_active==True:
            login(request, user)  # inicia sesión
            return redirect('/home/')# redirige a la página principal
        
    return render(request, 'registrar/login.html')


def register_view(request):
    if request.method == 'POST':
        form_validar = CrearPerfil(request.POST)
        form_personal = PerfilForm(request.POST)
        user = form_validar.save()       # primero guardas el usuario
        perfil = form_personal.save(commit=False)
        perfil.user = user               # luego lo asignas
        perfil.save() 
        print('hola')   
        return redirect('/login/')
    else:
        form_validar = CrearPerfil()   
        form_personal = PerfilForm()  

    context = {
        'form_validar': form_validar,
        'form_personal': form_personal
    }
    return render(request, 'registrar/register.html', context)
