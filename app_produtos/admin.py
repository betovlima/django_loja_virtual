from django.contrib import admin
from .models import Produto


# Opcional: Configuração para melhorar a exibição no admin
class ProdutoAdmin(admin.ModelAdmin):
    """
    Personaliza a forma como os produtos são exibidos no painel de administração.
    """
    # Campos a serem exibidos na lista de produtos
    list_display = ('nome', 'categoria', 'preco', 'estoque', 'id')
    # Adiciona filtros laterais
    list_filter = ('categoria', 'estoque')
    # Adiciona uma barra de pesquisa
    search_fields = ('nome', 'descricao')


# 2. Regista o modelo Produto e aplica a configuração ProdutoAdmin
admin.site.register(Produto, ProdutoAdmin)

# Se não quiseres personalização, bastava:
# admin.site.register(Produto)