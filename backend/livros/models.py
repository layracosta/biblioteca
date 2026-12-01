from django.db import models

class Livros(models.Model):
    TIPO_CHOICES = [
        ('FÍSICO','físico'),
        ('DIGITAL','Digital'),
    ]

    GENERO_CHOICES = [
        ('FICCAO', 'Ficcao'),
        ('TECNICO','Tecnico'),
        ('DIDATICO','Didatico')
    ]

    título = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    genero = models.CharField(max_length=100, choices=GENERO_CHOICES)
    ano_publicacao = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return f"{self.título} ({self.tipo}) ({self.genero})"