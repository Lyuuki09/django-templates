from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    # URLs para Especialidade
    path('especialidades/', views.especialidade_list, name='especialidade_list'),
    path('especialidades/nova/', views.especialidade_create, name='especialidade_create'),
    path('especialidades/<int:pk>/deletar/', views.especialidade_delete, name='especialidade_delete'),
    
    # URLs para Médico
    path('medicos/', views.medico_list, name='medico_list'),
    path('medicos/novo/', views.medico_create, name='medico_create'),
    path('medicos/<int:pk>/deletar/', views.medico_delete, name='medico_delete'),
]
