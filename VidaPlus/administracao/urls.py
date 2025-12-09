from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard_admin"),
    path("pacientes/", views.gerenciar_pacientes, name="admin_gerenciar_pacientes"),
    path("pacientes/<int:paciente_id>/excluir/", views.excluir_paciente, name="admin_excluir_paciente"),
    path("profissionais/", views.gerenciar_profissionais, name="admin_gerenciar_profissionais"),
    path(
        "profissionais/<int:profissional_id>/excluir/",
        views.excluir_profissional,
        name="admin_excluir_profissional",
    ),
]
