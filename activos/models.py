from django.db import models


class Activo(models.Model):
    """Representa un equipo o recurso físico registrado en el inventario."""

    class Estado(models.TextChoices):
        DISPONIBLE = "DISPONIBLE", "Disponible"
        PRESTADO = "PRESTADO", "Prestado"
        MANTENIMIENTO = "MANTENIMIENTO", "En Mantenimiento"

    # Código único interno para identificar el equipo en el inventario
    codigo_inventario = models.CharField(
        max_length=30,
        unique=True,
        help_text="Código interno único del equipo",
    )
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    # Controla si el activo está libre para prestar, asignado o en revisión
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.DISPONIBLE,
    )
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha_registro"]
        verbose_name = "Activo"
        verbose_name_plural = "Activos"

    def __str__(self):
        return f"{self.codigo_inventario} - {self.nombre} ({self.get_estado_display()})"