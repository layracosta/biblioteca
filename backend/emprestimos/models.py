from django.db import models

from livros.models import Livros
from leitores.models import Leitores

class Emprestimo(models.Model):

    STATUS_CHOICES = [
    ('EMPRESTADO','Emprestado'),
    ('DEVOLVIDO','Devolvido'),

    ]

    data_emprestimo = models.DateField()
    data_devolucao = models.DateField()
    status = models.CharField(max_length=10,choices=STATUS_CHOICES, default='EMPRESTADO')
    leitor = models.ForeignKey(Leitores,on_delete=models.CASCADE)
    livro = models.ForeignKey(Livros,on_delete=models.CASCADE)

def __str__(self):
    return f"{self.status} ({self.livro}) ({self.leitor})"