from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView
from .models import Cuadrilla

# Create your views here.

class CuadrillaListView(LoginRequiredMixin,ListView):
    model = Cuadrilla
    context_object_name = 'cuadrillas'
    template_name = 'cuadrilla/list.html'
    login_url = '/home/login'

class CuadrillaCreateView(LoginRequiredMixin,CreateView):
    model = Cuadrilla
    fields=['nombre','user','departamento']
    template_name = 'cuadrilla/crear.html'
    login_url='/home/login/'
    success_url='/cuadrilla/'
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
    
        form.fields['user'].queryset = form.fields['user'].queryset.filter(user__is_active=True)
        form.fields['departamento'].queryset = form.fields['departamento'].queryset.filter(is_active=True)
        return form


class CuadrillaUpdateView(LoginRequiredMixin,UpdateView):
    model = Cuadrilla
    fields=['nombre','user','departamento']
    template_name = 'cuadrilla/update.html'
    login_url='/home/login/'
    success_url = '/cuadrilla/'
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
    
        form.fields['user'].queryset = form.fields['user'].queryset.filter(user__is_active=True)
        form.fields['departamento'].queryset = form.fields['departamento'].queryset.filter(is_active=True)
        return form

def borrar_view(request,pk):
    obj = Cuadrilla.objects.get(pk=pk)
    context = {
        'obj':obj
    }
    if request.method == 'POST':
        obj = Cuadrilla.objects.get(pk=pk)
        obj.is_active =False
        obj.user = None
        obj.departamento = None
        obj.save()
        return redirect('/cuadrilla/')
    return render(request,'cuadrilla/borrar.html', context)
