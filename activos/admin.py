from django.contrib import admin
from .models import Activo


@admin.register(Activo)
class ActivoAdmin(admin.ModelAdmin):
    list_display = ("codigo_inventario", "nombre", "estado", "fecha_registro")
    list_filter = ("estado",)
    search_fields = ("codigo_inventario", "nombre")