# core/permissions.py
from rest_framework.permissions import BasePermission, SAFE_METHODS


class EsAdminOGestor(BasePermission):
    """Permite lectura a cualquiera (si aplica) y escritura/gestión solo a Admin o Gestor."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.is_staff or user.is_superuser:
            return True
        return user.groups.filter(name__in=["Admin", "Gestor"]).exists()