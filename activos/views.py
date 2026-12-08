from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from core.permissions import EsAdminOGestor
from .models import Activo
from .serializers import ActivoSerializer


class ActivoViewSet(viewsets.ModelViewSet):
    """CRUD de activos: lectura abierta/autenticada y gestión restringida a Admin/Gestor."""

    queryset = Activo.objects.all()
    serializer_class = ActivoSerializer

    def get_permissions(self):
        # Permite listar y consultar activos; exige rol Admin/Gestor para crear, editar o eliminar
        if self.action in ["list", "retrieve"]:
            return [IsAuthenticatedOrReadOnly()]
        return [EsAdminOGestor()]