from django.contrib import admin
from .models import Tarefa

class TarefaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'concluida', 'id')
    list_filter = ('concluida',)
    search_fields = ('titulo',)

admin.site.register(Tarefa, TarefaAdmin)