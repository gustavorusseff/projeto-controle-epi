from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Colaborador, EquipamentoEmprestimo
from .forms import ColaboradorForm


# --- View para Cadastrar Colaborador ---
def cadastrar_colaborador(request):
    if request.method == "POST":
        form = ColaboradorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Colaborador cadastrado com sucesso!")
            return redirect("cadastrar_colaborador")
        else:
            messages.error(request, "Erro ao cadastrar. Por favor, verifique os dados.")
    else:
        form = ColaboradorForm()

    return render(request, "colaboradores/cadastrar.html", {"form": form})


# --- View para o Relatório de Empréstimos ---
def relatorio_emprestimos(request):
    nome = request.GET.get("nome")
    emprestimos = EquipamentoEmprestimo.objects.all()

    if nome:
        emprestimos = emprestimos.filter(colaborador__nome__icontains=nome)

    return render(request, "colaboradores/relatorio.html", {"emprestimos": emprestimos})


# --- Bloco Novo ---


# --- View para Editar Colaborador ---
def editar_colaborador(request, id):
    # Usar get_object_or_404 é uma boa prática para tratar casos onde o ID não existe
    colaborador = get_object_or_404(Colaborador, id=id)

    if request.method == "POST":
        # Preenche o formulário com os dados enviados (request.POST) e
        # associa ao colaborador que estamos editando (instance=colaborador)
        form = ColaboradorForm(request.POST, instance=colaborador)
        if form.is_valid():
            form.save()
            messages.success(request, "Colaborador atualizado com sucesso!")
            return redirect("editar_colaborador", id=id)
    else:
        # Se for um GET, apenas exibe o formulário preenchido com os dados do colaborador
        form = ColaboradorForm(instance=colaborador)

    return render(request, "colaboradores/editar.html", {"form": form})


# --- View para Excluir Colaborador ---
def excluir_colaborador(request, id):
    colaborador = get_object_or_404(Colaborador, id=id)

    # Esta view só executa a exclusão se receber um POST.
    # Isso evita que o colaborador seja excluído acidentalmente por um link.
    if request.method == "POST":
        colaborador.delete()
        messages.success(request, "Colaborador excluído com sucesso!")
        # Após excluir, redireciona para a página de cadastro ou para uma lista de colaboradores
        return redirect("cadastrar_colaborador")

    # Se for um GET, mostra uma página de confirmação antes de excluir.
    return render(
        request, "colaboradores/confirmar_exclusao.html", {"colaborador": colaborador}
    )
