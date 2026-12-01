from django.urls import path
from .views import livros_lista, livros_detalhe

urlpatterns = [
    path('livros/', livros_lista),
    path('livros/<int:id>/', livros_detalhe),
]