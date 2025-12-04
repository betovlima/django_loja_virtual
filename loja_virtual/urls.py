from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tarefas/', include('app_tarefas.urls')),
    path('produtos/', include('app_produtos.urls')),
]
