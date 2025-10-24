from equipos.serializers import EquipoSerializer
from rest_framework import viewsets
from equipos.models import Equipo

class EquipoViewSet(viewsets.ModelViewSet):
    queryset = Equipo.objects.all()
    serializer_class = EquipoSerializer
