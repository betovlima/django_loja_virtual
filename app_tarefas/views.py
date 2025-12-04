from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Tarefa
from .forms import TarefaForm


def lista_tarefas(request):
    """
    READ: Obtém todas as tarefas, ordena-as e exibe a lista.
    """
    # Consulta a base de dados: Tarefa.objects.all() recupera todos os objetos.
    tarefas = Tarefa.objects.all()

    context = {
        'tarefas': tarefas  # O nome 'tarefas' será usado no template HTML
    }
    # Renderiza o template 'app_tarefas/lista_tarefas.html'
    return render(request, 'app_tarefas/lista_tarefas.html', context)


def criar_tarefa(request):
    """
    CREATE: Processa o formulário para adicionar uma nova tarefa.
    """
    # 1. Se for GET, inicializa um formulário vazio.
    form = TarefaForm()

    if request.method == 'POST':
        # 2. Se for POST, preenche o formulário com os dados submetidos.
        form = TarefaForm(request.POST)
        if form.is_valid():
            # 3. Se os dados forem válidos, salva no banco de dados.
            form.save()
            # 4. Redireciona para a lista de tarefas após o sucesso.
            # 'app_tarefas:lista' é o nome que demos ao URL da lista
            return redirect(reverse('app_tarefas:lista'))

    context = {
        'form': form
    }
    # Renderiza o template que contém o formulário.
    return render(request, 'app_tarefas/form_tarefa.html', context)


def editar_tarefa(request, pk):
    """
    UPDATE: Obtém e edita uma tarefa existente pelo seu ID (pk).
    """
    # Obtém a tarefa pelo ID (pk) ou retorna erro 404 (Not Found)
    tarefa = get_object_or_404(Tarefa, pk=pk)

    # 1. Se for GET, cria o formulário preenchido com a instância da tarefa.
    form = TarefaForm(instance=tarefa)

    if request.method == 'POST':
        # 2. Se for POST, preenche o formulário com os dados da requisição E a instância.
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            # 3. Salva as alterações na mesma instância.
            form.save()
            # 4. Redireciona para a lista.
            return redirect(reverse('app_tarefas:lista'))

    context = {
        'form': form,
        'tarefa': tarefa
    }
    # Reutiliza o template de formulário.
    return render(request, 'app_tarefas/form_tarefa.html', context)


def apagar_tarefa(request, pk):
    """
    DELETE: Apaga a tarefa após confirmação.
    """
    tarefa = get_object_or_404(Tarefa, pk=pk)

    if request.method == 'POST':
        # Se o formulário de confirmação for submetido, apaga a tarefa
        tarefa.delete()
        # Redireciona para a lista
        return redirect(reverse('app_tarefas:lista'))

    context = {
        'tarefa': tarefa  # Passa a tarefa para o template de confirmação
    }
    # Renderiza o template para confirmação de apagar.
    return render(request, 'app_tarefas/apagar_tarefa.html', context)
