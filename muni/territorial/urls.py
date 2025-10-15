
from django.urls import path
from . import views


app_name = 'territorial'
urlpatterns = [
    path('', views.TerritorialListView.as_view(), name='cuadrilla'),
    path('crear/', views.TerritorialCreateView.as_view(), name='crear'),
    path('update/<int:pk>/', views.TerritorialUpdateView.as_view(), name='update'),
    path('borrar/<int:pk>/',views.borrar_view, name='borrar')



    

]
