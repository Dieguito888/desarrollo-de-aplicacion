from django.conf import settings
from django.db import models
from activos.models import Activo


class Prestamo(models.Model):
    """Registra la solicitud, aprobación y devolución de un activo por un usuario."""

    class EstadoPrestamo(models.TextChoices):
        PENDIENTE = "PENDIENTE", "Pendiente"
        ACTIVO = "ACTIVO", "Activo"
        DEVUELTO = "DEVUELTO", "Devuelto"

    # Activo solicitado y usuario que realiza la solicitud
    activo = models.ForeignKey(
        Activo,
        on_delete=models.PROTECT,
        related_name="prestamos",
    )
    solicitante = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="prestamos_solicitados",
    )
    # Estado actual dentro del flujo del préstamo
    estado = models.CharField(
        max_length=15,
        choices=EstadoPrestamo.choices,
        default=EstadoPrestamo.PENDIENTE,
    )
    observaciones = models.TextField(blank=True)
    fecha_solicitud = models.DateTimeField(auto_now_add=True)
    fecha_devolucion = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-fecha_solicitud"]
        verbose_name = "Préstamo"
        verbose_name_plural = "Préstamos"

    def __str__(self):
        return f"Préstamo #{self.pk} - {self.activo.codigo_inventario} ({self.get_estado_display()})"