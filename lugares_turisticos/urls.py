from django.urls import path
from . import views

app_name = 'lugares_turisticos'  

urlpatterns = [
    path('roatan/', views.roatan, name='roatan'),
    path('copan/', views.copan, name='copan'),
    path('pbonito/', views.pbonito, name='pbonito'),
    path('yojoa/', views.yojoa, name='yojoa'),
    path('utila/', views.utila, name='utila'),
    path('ccochinos/', views.ccochinos, name='ccochinos'),
    path('la-ceiba/', views.ceiba, name='ceiba'),
    path('tela/', views.tela, name='tela'),
]