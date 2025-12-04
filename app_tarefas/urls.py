from django.urls import path
from . import views

# Define o namespace da aplicação para ser usado nos templates
app_name = 'app_tarefas'

urlpatterns = [
    # Mapeamento das 4 operações CRUD
    path('', views.lista_tarefas, name='lista'),             # READ (http://127.0.0.1:8000/)
    path('nova/', views.criar_tarefa, name='nova'),          # CREATE (http://127.0.0.1:8000/nova/)
    path('editar/<int:pk>/', views.editar_tarefa, name='editar'), # UPDATE (http://127.0.0.1:8000/editar/1/)
    path('apagar/<int:pk>/', views.apagar_tarefa, name='apagar'), # DELETE (http://127.0.0.1:8000/apagar/1/)
]