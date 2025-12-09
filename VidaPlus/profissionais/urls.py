from django.urls import path

from . import views

urlpatterns = [
    path("", views.listar_profissionais, name="listar_profissionais"),
    path("cadastrar/", views.cadastrar_profissional, name="cadastrar_profissional"),
    path("login/", views.login_profissional, name="login_profissional"),
    path("logout/", views.logout_profissional, name="logout_profissional"),
    path("area/", views.area_profissional, name="area_profissional"),
    path("receitas/emitir/", views.emitir_receita, name="emitir_receita"),
    path("consultas/<int:consulta_id>/aceitar/", views.aceitar_consulta, name="aceitar_consulta"),
    path("consultas/<int:consulta_id>/recusar/", views.recusar_consulta, name="recusar_consulta"),
    path("consultas/<int:consulta_id>/remarcar/", views.remarcar_consulta, name="remarcar_consulta"),
]
