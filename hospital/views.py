from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Especialidade, Medico
from .forms import EspecialidadeForm, MedicoForm

# Create your views here.
# Desenvolvido por: Leandro

def home(request):
    """Página inicial do sistema"""
    return render(request, 'hospital/home.html')

# Views para Especialidade
def especialidade_list(request):
    """Lista todas as especialidades"""
    especialidades = Especialidade.objects.all()
    return render(request, 'hospital/especialidade_list.html', {'especialidades': especialidades})

def especialidade_create(request):
    """Cria uma nova especialidade"""
    if request.method == 'POST':
        form = EspecialidadeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Especialidade criada com sucesso!')
            return redirect('especialidade_list')
    else:
        form = EspecialidadeForm()
    return render(request, 'hospital/especialidade_form.html', {'form': form, 'title': 'Nova Especialidade'})

def especialidade_delete(request, pk):
    """Deleta uma especialidade"""
    especialidade = get_object_or_404(Especialidade, pk=pk)
    if request.method == 'POST':
        especialidade.delete()
        messages.success(request, 'Especialidade deletada com sucesso!')
        return redirect('especialidade_list')
    return render(request, 'hospital/especialidade_confirm_delete.html', {'especialidade': especialidade})

# Views para Médico
def medico_list(request):
    """Lista todos os médicos"""
    medicos = Medico.objects.all()
    return render(request, 'hospital/medico_list.html', {'medicos': medicos})

def medico_create(request):
    """Cria um novo médico"""
    if request.method == 'POST':
        form = MedicoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Médico criado com sucesso!')
            return redirect('medico_list')
    else:
        form = MedicoForm()
    return render(request, 'hospital/medico_form.html', {'form': form, 'title': 'Novo Médico'})

def medico_delete(request, pk):
    """Deleta um médico"""
    medico = get_object_or_404(Medico, pk=pk)
    if request.method == 'POST':
        medico.delete()
        messages.success(request, 'Médico deletado com sucesso!')
        return redirect('medico_list')
    return render(request, 'hospital/medico_confirm_delete.html', {'medico': medico})
