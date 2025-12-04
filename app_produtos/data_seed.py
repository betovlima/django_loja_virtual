from .models import Produto

# Lista de produtos de teste com URLs do Unsplash
PRODUTOS_TESTE = [
    {
        'nome': 'Cadeira Ergonómica',
        'categoria': 'Mobiliário',
        'descricao': 'Cadeira de escritório ergonómica com ajuste de altura, suporte lombar e braços ajustáveis. Projetada para longas horas de trabalho.',
        'preco': 1299.90,
        'estoque': 20,
        # URL do Unsplash para Móveis
        'imagem': 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=400&h=300&fit=crop'
    },
    {
        'nome': 'Fone de Ouvido Bluetooth',
        'categoria': 'Acessórios',
        'descricao': 'Fone de ouvido sem fio com cancelamento de ruído ativo, qualidade de som excepcional e autonomia de 30 horas.',
        'preco': 899.90,
        'estoque': 50,
        # URL do Unsplash para Tecnologia
        'imagem': 'https://images.unsplash.com/photo-1505740420928-5e560c06a244?w=400&h=300&fit=crop'
    },
    {
        'nome': 'Smart TV 55"',
        'categoria': 'Eletrónicos',
        'descricao': 'Televisão inteligente 4K com tela de 55 polegadas, sistema operacional integrado e suporte para streaming em alta resolução.',
        'preco': 3299.90,
        'estoque': 12,
        # URL do Unsplash para TV
        'imagem': 'https://images.unsplash.com/photo-1593305841369-ed845344cf72?w=400&h=300&fit=crop'
    },
    {
        'nome': 'Monitor Curvo Gamer',
        'categoria': 'Eletrónicos',
        'descricao': 'Monitor de 34 polegadas curvo com taxa de atualização de 144Hz para uma experiência de jogo imersiva.',
        'preco': 1850.00,
        'estoque': 8,
        # URL do Unsplash para Monitores
        'imagem': 'https://images.unsplash.com/photo-1598380872212-fcb11915c7e1?w=400&h=300&fit=crop'
    },
]


def popular_produtos():
    """
    Cria os produtos na base de dados se eles ainda não existirem.
    """
    print("A popular a base de dados com produtos de teste...")

    produtos_criados = 0
    for dados in PRODUTOS_TESTE:
        if not Produto.objects.filter(nome=dados['nome']).exists():
            Produto.objects.create(**dados)
            produtos_criados += 1

    if produtos_criados > 0:
        print(f"{produtos_criados} produtos criados com sucesso.")
    else:
        print("A base de dados de produtos já está preenchida. Nenhum novo produto criado.")


if __name__ == '__main__':
    # Este if só é executado se correres este ficheiro diretamente,
    # mas vamos correr através do shell do Django.
    popular_produtos()