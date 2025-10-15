from django.contrib import admin
from django.urls import path, include
from . import views

app_name = 'departamento'
urlpatterns = [
    path('', views.DepartamentoListView.as_view(),name='departamento'),
    path('crear/', views.DepartamentoCreateView.as_view(),name='crear'),
    path('update/<int:pk>', views.DepartamentoUpdateView.as_view(),name='update'),
    path('borrar/<int:id>', views.borrar_view,name='borrar'),



    

]
