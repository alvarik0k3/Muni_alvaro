from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group
from registrar.models import Perfil
from .forms import EditarForm, EmailForm, GroupForm
from registrar.forms import CrearPerfil, PerfilForm 
# Create your views here.

def gestion_usurario_view(request):
    user = Perfil.objects.all()
    context={'user':user}
    if request.method == 'POST':
            if  request.POST.get('borrar') is not None:
                context={
                    'usuario':Perfil.objects.get(pk=request.POST.get('borrar'))
                }
                return render(request, 'SECPLA/borrar.html', context)

            if  request.POST.get('accion') is not None:
                form1 = CrearPerfil()
                form2 = PerfilForm()
                context={
                    'form1':form1,
                    'form2':form2,
                    'group': Group.objects.all(),
                    
                }
                return render(request, 'SECPLA/crear.html', context)
            if  request.POST.get('editar') is not None:
                obj = Perfil.objects.get(pk =request.POST.get('editar'))
                obj_user = obj.user
                form1 = EditarForm(instance=obj)
                form2 = EmailForm(instance=obj_user)
                context={
                    'form1':form1,
                    'form2':form2,
                    'group': Group.objects.all(),
                    'obj':obj
                }
                return render(request, 'SECPLA/editar.html', context)
                
                


    return render(request, 'SECPLA/gestion.html', context)

def borrar_view(request):
    if request.method=='POST':
        if  request.POST.get('si') is not None:
            perfil = Perfil.objects.get(pk=request.POST.get('si'))
            perfil.user.is_active = False
            perfil.user.save()
            return redirect('/secpla/gestion_usuario/')
        if  request.POST.get('no') is not  None:
            return redirect('/secpla/gestion_usuario/')
    
def crear_view(request):
    if request.method == 'POST':
        form_validar = CrearPerfil(request.POST)
        form_personal = PerfilForm(request.POST)
        user = form_validar.save()      
        perfil = form_personal.save(commit=False)
        perfil.user = user
        grupo_id = request.POST.get('grupo')
        grupo = Group.objects.get(pk=grupo_id)
        perfil.grupo = grupo              
        perfil.save() 
        return redirect('/secpla/gestion_usuario/')

def editar_view(request,id):
    if request.method == 'POST':
        perfil = Perfil.objects.get(pk=id)
        form1 = EditarForm(request.POST, instance=perfil)
        form2 = EmailForm(request.POST, instance=perfil.user)
        form1.save()
        form2.save()
        grupo_id = request.POST.get('grupo')
        grupo = Group.objects.get(pk=grupo_id)
        perfil.grupo = grupo              
        perfil.save()  
        return redirect('/secpla/gestion_usuario/')

def roles_view(request):
    form = GroupForm()
    roles =Group.objects.all()
    context = {
        'roles':roles,
        'group':form,
    }
    if request.method == 'POST':
        form = GroupForm(request.POST)
        form.save()
    return render(request, 'SECPLA/roles.html',context)

def secpla_view(request):
    return render(request,'SECPLA/secpla.html')
    
        
                

