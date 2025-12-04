# app_produtos/views.py

from django.shortcuts import render
from .models import Produto
from django.core.serializers import serialize  # Importamos o serializador


def lista_produtos(request):
    """
    Carrega todos os produtos do banco de dados e serializa-os para JavaScript.
    """
    # 1. Busca todos os produtos.
    produtos_qs = Produto.objects.all()

    # 2. Serializa (converte para JSON) os dados para que o JavaScript os leia facilmente.
    produtos_json = serialize('json', produtos_qs,
                              fields=('nome', 'categoria', 'descricao', 'preco', 'estoque', 'imagem'))

    context = {
        'produtos_json': produtos_json,
    }
    # Renderiza o template que vais fornecer.
    return render(request, 'app_produtos/lista_produtos.html', context)