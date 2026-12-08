from django.contrib import admin
from .models import Prestamo


@admin.register(Prestamo)
class PrestamoAdmin(admin.ModelAdmin):
    list_display = ("id", "activo", "solicitante", "estado", "fecha_solicitud", "fecha_devolucion")
    list_filter = ("estado",)
    search_fields = ("activo__codigo_inventario", "activo__nombre", "solicitante__username")