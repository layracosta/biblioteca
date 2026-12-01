from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Livros
from .serializers import LivrosSerializer

@api_view(['GET', 'POST'])
def livros_lista(request):
    if request.method == 'GET':
        livros = Livros.objects.all()
        serializer = LivrosSerializer(livros, many=True)
        return Response(serializer.data)

    serializer = LivrosSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def livros_detalhe(request, id):
    try:
        livro = Livros.objects.get(id=id)
    except Livros.DoesNotExist:
        return Response({'detail': 'Livro não encontrado.'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = LivrosSerializer(livro)
        return Response(serializer.data)

    if request.method == 'DELETE':
        livro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    parcial = request.method == 'PATCH'
    serializer = LivrosSerializer(livro, data=request.data, partial=parcial)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
