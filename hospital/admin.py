from django.contrib import admin
from .models import Especialidade, Medico

@admin.register(Especialidade)
class EspecialidadeAdmin(admin.ModelAdmin):
    list_display = ['nome', 'ativa', 'data_criacao']
    list_filter = ['ativa', 'data_criacao']
    search_fields = ['nome', 'descricao']
    list_editable = ['ativa']
    ordering = ['nome']

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'crm', 'especialidade', 'ativo', 'data_criacao']
    list_filter = ['ativo', 'sexo', 'especialidade', 'data_criacao']
    search_fields = ['nome', 'crm', 'email']
    list_editable = ['ativo']
    ordering = ['nome']
    raw_id_fields = ['especialidade']
