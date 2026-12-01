from rest_framework import serializers
from .models import Livros

class LivrosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livros
        fields = ['título', 'id', 'autor', 'genero', 'tipo', 'ano_publicacao']