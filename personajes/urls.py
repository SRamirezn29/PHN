from django.urls import path
from . import views

app_name = 'personajes'  

urlpatterns = [
    path('personajes/', views.personajes, name='personajes'),

]
