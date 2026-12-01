from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Emprestimo
from .serializers import EmprestimoSerializer

@api_view(['GET'])
def listar_emprestimos(request):
    emprestimos = Emprestimo.objects.all()
    serializer = EmprestimoSerializer(emprestimos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def listar_devolucoes(request):
    devolucoes = Emprestimo.objects.filter(status='DEVOLVIDO')
    serializer = EmprestimoSerializer(devolucoes, many=True)
    return Response(serializer.data)

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Emprestimo
from .serializers import EmprestimoSerializer

class EmprestimoViewSet(viewsets.ModelViewSet):
    queryset = Emprestimo.objects.all()
    serializer_class = EmprestimoSerializer

    @action(detail=False, methods=['get'])
    def devolucoes(self, request):
        devolucoes = Emprestimo.objects.filter(status='DEVOLVIDO')
        serializer = self.get_serializer(devolucoes, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def pagas(self, request):
        emprestado = Emprestimo.objects.filter(status='EMPRESTADO')
        serializer = self.get_serializer(emprestado, many=True)
        return Response(serializer.data)