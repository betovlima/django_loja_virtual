from django import forms
from .models import Tarefa

class TarefaForm(forms.ModelForm):
    """
    ModelForm para criar o formulário HTML a partir do modelo Tarefa.
    """
    class Meta:
        model = Tarefa
        fields = ['titulo', 'concluida']