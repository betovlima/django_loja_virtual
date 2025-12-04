from django.db import models


class Tarefa(models.Model):
    """
    Define o modelo de dados para uma Tarefa.
    """
    titulo = models.CharField(max_length=200)
    concluida = models.BooleanField(default=False)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.titulo