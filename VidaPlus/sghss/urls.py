from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.site_home, name="site_home"),
    path("", include("pacientes.urls")),
    path("profissionais/", include("profissionais.urls")),
    path("admin-area/", include("administracao.urls")),
    path("api/pacientes/", include("pacientes.api_urls")),
    path("api/profissionais/", include("profissionais.api_urls")),
]
