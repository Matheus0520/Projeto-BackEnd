from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import get_object_or_404, redirect, render

from pacientes.models import Consulta, Paciente
from profissionais.models import ProfissionalSaude


def _somente_admin(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


@user_passes_test(_somente_admin, login_url="/admin/login/")
def dashboard(request):
    contexto = {
        "total_pacientes": Paciente.objects.count(),
        "total_profissionais": ProfissionalSaude.objects.count(),
        "consultas_marcadas": Consulta.objects.filter(cancelada=False).count(),
        "consultas_canceladas": Consulta.objects.filter(cancelada=True).count(),
    }
    return render(request, "administracao/dashboard.html", contexto)


@user_passes_test(_somente_admin, login_url="/admin/login/")
def gerenciar_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, "administracao/gerenciar_pacientes.html", {"pacientes": pacientes})


@user_passes_test(_somente_admin, login_url="/admin/login/")
def excluir_paciente(request, paciente_id):
    if request.method == "POST":
        paciente = get_object_or_404(Paciente, id=paciente_id)
        paciente.delete()
    return redirect("admin_gerenciar_pacientes")


@user_passes_test(_somente_admin, login_url="/admin/login/")
def gerenciar_profissionais(request):
    profissionais = ProfissionalSaude.objects.all()
    return render(request, "administracao/gerenciar_profissionais.html", {"profissionais": profissionais})


@user_passes_test(_somente_admin, login_url="/admin/login/")
def excluir_profissional(request, profissional_id):
    if request.method == "POST":
        profissional = get_object_or_404(ProfissionalSaude, id=profissional_id)
        profissional.delete()
    return redirect("admin_gerenciar_profissionais")
