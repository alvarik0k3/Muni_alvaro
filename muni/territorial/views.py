from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView ,UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Territorial
# Create your views here.

class TerritorialListView(LoginRequiredMixin, ListView):
    model = Territorial
    template_name = 'territorial/list.html'
    context_object_name = 'territoriales'
    login_url = '/login/'

class TerritorialCreateView(LoginRequiredMixin, CreateView):
    model = Territorial
    fields = ['user']
    template_name ='territorial/crear.html'
    login_url = '/login/'
    success_url = '/territorial/'
    def get_form(self,form_class= None):
        form = super().get_form(form_class)
        form.fields['user'].queryset = form.fields['user'].queryset.filter(user__is_active= True)
        return form

class TerritorialUpdateView(LoginRequiredMixin, UpdateView):
    model = Territorial
    fields = ['user']
    template_name = 'territorial/update.html'
    login_url = '/login/'
    success_url = '/territorial/'
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['user'].queryset = form.fields['user'].queryset.filter(user__is_active=True)
        return form

def borrar_view(request, pk):
    obj = Territorial.objects.get(pk=pk)
    context={
        'obj':obj
    }
    if request.method =='POST':
        obj.is_active = False
        obj.user = None
        obj.save()
        return redirect('/territorial/')

    return render(request, 'territorial/borrar.html',context)
