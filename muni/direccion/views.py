from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView , CreateView, DeleteView, UpdateView
from .models import Direccion
from registrar.models import Perfil
from django.shortcuts import render , redirect

class DireccionListView(LoginRequiredMixin, ListView):
    model = Direccion
    template_name = 'direccion/listar.html'
    context_object_name = 'direcciones'
    login_url = '/home/login/'

    

class DireccionCreateView(LoginRequiredMixin,CreateView):
    model = Direccion
    fields = ['nombre', 'user']
    template_name = 'direccion/crear.html'
    login_url = '/home/login/'
    def get_form(self,form_class=None):
        form = super().get_form(form_class)
        form.fields['user'].queryset= form.fields['user'].queryset.filter(user__is_active=True)
        return form

def borrar_view(request,id):
    direccion = Direccion.objects.get(pk=id)
    context = {
        'direccion':direccion
    }
    if request.method =='POST':
            direccion.is_active = False
            direccion.save()
            direccion.user = None
            direccion.save()
            return redirect('/direccion/')
    return render(request, 'direccion/borrar.html', context)

class DireccionUpdateView(LoginRequiredMixin, UpdateView):
    model = Direccion
    fields = ['nombre','user']
    template_name = 'direccion/update.html'
    login_url = '/home/login/'
    success_url = '/direccion/'
    def get_form(self,form_class=None):
        form = super().get_form(form_class)
        form.fields['user'].queryset= form.fields['user'].queryset.filter(user__is_active=True)
        return form


