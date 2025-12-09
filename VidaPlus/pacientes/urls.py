from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_paciente, name="login_paciente"),
    path("logout/", views.logout_paciente, name="logout_paciente"),
    path("area/", views.area_paciente, name="area_paciente"),
    path("pacientes/cadastrar/", views.cadastrar_paciente, name="cadastrar_paciente"),
    path("consultas/", views.listar_consultas, name="listar_consultas"),
    path("consultas/agendar/", views.agendar_consulta, name="agendar_consulta"),
    path("consultas/<int:consulta_id>/cancelar/", views.cancelar_consulta, name="cancelar_consulta"),
    path("pacientes/<int:paciente_id>/historico/", views.historico_paciente, name="historico_paciente"),
]
