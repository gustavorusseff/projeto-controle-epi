from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ControleEPI
from .forms import ControleEPIForm
from django import forms

@login_required
def home(request):
    return render(request, 'home.html')

def cadastrar_controle_epi(request):
    if request.method == 'POST':
        form = ControleEPIForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Controle de EPI cadastrado com sucesso!')
            return redirect('listar_controle_epi')
        else:
            messages.error(request, 'Erro ao cadastrar Controle de EPI.')
    else:
        form = ControleEPIForm()
    return render(request, 'controleepi/cadastrar.html', {'form': form})

class StatusForm(forms.ModelForm):
    class Meta:
        model = ControleEPI
        fields = ['status', 'data_devolucao_efetiva', 'observacao_devolucao']

def editar_status_epi(request, id):
    controle = get_object_or_404(ControleEPI, id=id)
    if request.method == 'POST':
        form = StatusForm(request.POST, instance=controle)
        if form.is_valid():
            form.save()
            messages.success(request, 'Status atualizado com sucesso!')
            return redirect('listar_controle_epi')
        else:
            messages.error(request, 'Erro ao atualizar status.')
    else:
        form = StatusForm(instance=controle)
    return render(request, 'controleepi/editar_status.html', {'form': form, 'controle': controle})

def relatorio_controle_epi(request):
    nome_colaborador = request.GET.get('colaborador')
    nome_equipamento = request.GET.get('equipamento')
    status = request.GET.get('status')
    controles = ControleEPI.objects.all()
    if nome_colaborador:
        controles = controles.filter(colaborador__nome__icontains=nome_colaborador)
    if nome_equipamento:
        controles = controles.filter(equipamento__nome__icontains=nome_equipamento)
    if status:
        controles = controles.filter(status=status)
    return render(request, 'controleepi/relatorio.html', {'controles': controles})

def listar_controle_epi(request):
    nome_colaborador = request.GET.get('colaborador')
    nome_equipamento = request.GET.get('equipamento')
    status = request.GET.get('status')
    controles = ControleEPI.objects.all()
    if nome_colaborador:
        controles = controles.filter(colaborador__nome__icontains=nome_colaborador)
    if nome_equipamento:
        controles = controles.filter(equipamento__nome__icontains=nome_equipamento)
    if status:
        controles = controles.filter(status=status)
    return render(request, 'controleepi/listar.html', {'controles': controles})