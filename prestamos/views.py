from django.db import transaction
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from activos.models import Activo
from core.permissions import EsAdminOGestor
from .models import Prestamo
from .serializers import PrestamoSerializer


class PrestamoViewSet(viewsets.ModelViewSet):
    """Gestiona solicitudes de préstamos y sus transiciones de estado (aprobar/devolver)."""

    queryset = Prestamo.objects.select_related("activo", "solicitante").all()
    serializer_class = PrestamoSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        # Filtra los préstamos según el usuario; permite ver todos durante pruebas sin sesión
        user = self.request.user
        if not user.is_authenticated:
            return self.queryset
        if user.is_staff or user.is_superuser or user.groups.filter(name__in=["Admin", "Gestor"]).exists():
            return self.queryset
        return self.queryset.filter(solicitante=user)

    def perform_create(self, serializer):
        """Asigna al usuario autenticado como solicitante inicial en estado PENDIENTE."""
        serializer.save(
            solicitante=self.request.user,
            estado=Prestamo.EstadoPrestamo.PENDIENTE,
        )

    @action(detail=True, methods=["post"], permission_classes=[EsAdminOGestor])
    def aprobar(self, request, pk=None):
        """Aprueba un préstamo PENDIENTE y marca el activo como PRESTADO."""
        with transaction.atomic():
            prestamo = self.get_object()
            if prestamo.estado != Prestamo.EstadoPrestamo.PENDIENTE:
                return Response(
                    {"detail": "Solo se pueden aprobar préstamos en estado PENDIENTE."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            activo = prestamo.activo
            if activo.estado != Activo.Estado.DISPONIBLE:
                return Response(
                    {"detail": f"El activo no está DISPONIBLE (estado actual: {activo.get_estado_display()})."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Pasa el préstamo a ACTIVO y marca el activo como PRESTADO
            prestamo.estado = Prestamo.EstadoPrestamo.ACTIVO
            prestamo.save(update_fields=["estado"])

            activo.estado = Activo.Estado.PRESTADO
            activo.save(update_fields=["estado"])

        return Response(self.get_serializer(prestamo).data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"], permission_classes=[EsAdminOGestor])
    def devolver(self, request, pk=None):
        """Marca un préstamo ACTIVO como DEVUELTO y libera el activo a DISPONIBLE."""
        with transaction.atomic():
            prestamo = self.get_object()
            if prestamo.estado != Prestamo.EstadoPrestamo.ACTIVO:
                return Response(
                    {"detail": "Solo se pueden devolver préstamos que estén ACTIVO."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Marca el préstamo como DEVUELTO con fecha actual y deja el activo DISPONIBLE
            prestamo.estado = Prestamo.EstadoPrestamo.DEVUELTO
            prestamo.fecha_devolucion = timezone.now()
            prestamo.save(update_fields=["estado", "fecha_devolucion"])

            activo = prestamo.activo
            activo.estado = Activo.Estado.DISPONIBLE
            activo.save(update_fields=["estado"])

        return Response(self.get_serializer(prestamo).data, status=status.HTTP_200_OK)