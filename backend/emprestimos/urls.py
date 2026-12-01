from django.urls import path
from .views import listar_emprestimos, listar_devolucoes

urlpatterns = [
    path('emprestimos/', listar_emprestimos),
    path('emprestimos/devolucoes/', listar_devolucoes),
]