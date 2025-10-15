from django.contrib import admin
from django.urls import path
from . import views

app_name = 'cuadrilla'
urlpatterns=[
    path('', views.CuadrillaListView.as_view(),name='cuadrilla'),
    path('editar/<int:pk>', views.CuadrillaUpdateView.as_view(),name='update'),
    path('crear/', views.CuadrillaCreateView.as_view(),name='crear'),
    path('borrar/<int:pk>', views.borrar_view,name='borrar')


]