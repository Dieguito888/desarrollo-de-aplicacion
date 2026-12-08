from rest_framework import serializers
from activos.models import Activo
from .models import Prestamo


class PrestamoSerializer(serializers.ModelSerializer):
    """Serializa los préstamos y valida que el activo esté disponible al solicitar."""

    # Campos de solo lectura para mostrar información amigable en el frontend
    activo_codigo = serializers.CharField(
        source="activo.codigo_inventario",
        read_only=True,
    )
    activo_nombre = serializers.CharField(
        source="activo.nombre",
        read_only=True,
    )
    solicitante_username = serializers.CharField(
        source="solicitante.username",
        read_only=True,
    )
    estado_display = serializers.CharField(
        source="get_estado_display",
        read_only=True,
    )

    class Meta:
        model = Prestamo
        fields = [
            "id",
            "activo",
            "activo_codigo",
            "activo_nombre",
            "solicitante",
            "solicitante_username",
            "estado",
            "estado_display",
            "observaciones",
            "fecha_solicitud",
            "fecha_devolucion",
        ]
        # El solicitante se asigna automáticamente y el estado inicial lo gestiona el flujo
        read_only_fields = [
            "id",
            "solicitante",
            "estado",
            "fecha_solicitud",
        ]

    def validate_activo(self, activo: Activo):
        """Impide crear un préstamo nuevo sobre un activo que no esté DISPONIBLE."""
        if self.instance is None and activo.estado != Activo.Estado.DISPONIBLE:
            raise serializers.ValidationError(
                f"El activo '{activo.codigo_inventario}' no está disponible (estado actual: {activo.get_estado_display()})."
            )
        return activo