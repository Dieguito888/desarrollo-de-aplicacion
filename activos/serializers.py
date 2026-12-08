# activos/serializers.py
from rest_framework import serializers
from .models import Activo


class ActivoSerializer(serializers.ModelSerializer):
    """Serializa y valida los datos de los activos del inventario."""

    # Campo de solo lectura que muestra la etiqueta legible del estado (ej. "Disponible")
    estado_display = serializers.CharField(
        source="get_estado_display",
        read_only=True,
    )

    class Meta:
        model = Activo
        fields = [
            "id",
            "codigo_inventario",
            "nombre",
            "descripcion",
            "estado",
            "estado_display",
            "fecha_registro",
        ]
        read_only_fields = ["id", "fecha_registro"]

    def validate_codigo_inventario(self, value):
        """Normaliza el código de inventario en mayúsculas y sin espacios extras."""
        return value.strip().upper()