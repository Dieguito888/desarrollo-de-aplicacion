# core/urls.py
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from activos.views import ActivoViewSet
from prestamos.views import PrestamoViewSet
from webapp.views import home

# Router automático para los endpoints REST de la API
router = DefaultRouter()
router.register(r"activos", ActivoViewSet, basename="activo")
router.register(r"prestamos", PrestamoViewSet, basename="prestamo")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    # Endpoints principales: /api/activos/ y /api/prestamos/
    path("api/", include(router.urls)),
    # Endpoints de login/logout de sesión para pruebas y navegador
    path("api-auth/", include("rest_framework.urls")),
]