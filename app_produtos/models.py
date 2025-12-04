from django.db import models


class Produto(models.Model):
    """
    Define o modelo para um Produto, seguindo a estrutura visual fornecida.
    """
    nome = models.CharField(max_length=150)
    categoria = models.CharField(max_length=50)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.IntegerField(default=0)
    # Assumimos que as imagens serão armazenadas em 'media/produtos/'
    imagem = models.CharField(max_length=255, default='URL_DA_IMAGEM_PADRAO')

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome