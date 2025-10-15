from django.shortcuts import render, redirect
from django.views.generic import CreateView, ListView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Departamento
# Create your views here.


class DepartamentoListView(LoginRequiredMixin, ListView):
    model = Departamento
    template_name='departamento/list.html'
    login_url ='/home/login/'
    context_object_name = 'departamentos'

class DepartamentoCreateView(LoginRequiredMixin, CreateView):
    model = Departamento
    fields = ['nombre','direccion','user']
    template_name = 'departamento/crear.html'
    login_url ='home/login/'
    success_url = '/departamento/'
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['user'].queryset = form.fields['user'].queryset.filter(user__is_active=True)
        form.fields['direccion'].queryset = form.fields['direccion'].queryset.filter(is_active=True)
        return form

class DepartamentoUpdateView(LoginRequiredMixin,UpdateView):
    model = Departamento
    fields =['nombre','direccion','user']
    template_name = 'departamento/update.html'
    login_url ='home/login/'
    success_url = '/departamento/'
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['user'].queryset = form.fields['user'].queryset.filter(user__is_active=True)
        form.fields['direccion'].queryset =  form.fields['direccion'].queryset.filter(is_active=True)
        return form


def borrar_view(request,id):
    departamento = Departamento.objects.get(pk=id)
    context = {
        'departamento':departamento
    }
    if request.method =='POST':
            departamento.is_active = False
            departamento.save()
            departamento.user = None
            departamento.save()
            departamento.direccion = None
            departamento.save()
            return redirect('/departamento/')
    return render(request, 'departamento/borrar.html', context)

