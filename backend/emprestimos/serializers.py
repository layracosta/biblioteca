from rest_framework import serializers
from .models import Emprestimo

class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(source='leitor.nome', read_only=True)
    livro_título = serializers.CharField(source='livro.título', read_only=True)

class Meta:
    model = Emprestimo
    fields = [
        'id', 'livro',  'data_emprestimo', 'data_devolucao', 'status', 'leitor', 'status', 
    ]
  
def validate_data(self, data):
    if data <= 1450:
        raise serializers.ValidationError('A data precisa estar entre 1450 e 2026.')
    return data