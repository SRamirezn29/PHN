from django.urls import path
from . import views

app_name = 'museos'

urlpatterns = [
    path('museo/', views.mariposa, name='mariposa'),
    path('museo/identidad/', views.mid, name='mid'),
    path('antropologia/', views.antropologia, name='antropologia'),
    path('militar/', views.militar, name='militar'),
    path('mcopan/', views.mcopan, name='mcopan'),
    path('mgarifuna/', views.mgarifuna, name='mgarifuna'),
    path('arte/', views.arte, name='arte'),
    path('hnatural/', views.hnatural, name='hnatural'),
]
