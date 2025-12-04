from django.urls import path
from . import views

app_name = 'app_produtos'

urlpatterns = [
    path('', views.lista_produtos, name='lista'),
]