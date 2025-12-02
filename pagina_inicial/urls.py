from django.urls import path, include
from . import views

app_name = 'pagina_inicial'

urlpatterns = [
    path('', views.index, name='index'),
    path('planificar_viaje/', views.planificar_viaje, name='planificar_viaje'),
    path('diseñadores/', views.diseñadores, name='diseñadores'),
]
