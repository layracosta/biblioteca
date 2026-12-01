from rest_framework import viewsets
from .models import Leitores
from .serializers import LeitoresSerializer

class LeitoresViewSet(viewsets.ModelViewSet):
    queryset = Leitores.objects.all()
    serializer_class = LeitoresSerializer