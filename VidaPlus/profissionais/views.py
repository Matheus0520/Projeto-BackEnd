from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from pacientes.models import Consulta, Paciente

from .models import ProfissionalSaude, ReceitaDigital


def listar_profissionais(request):
    profissionais = ProfissionalSaude.objects.all()
    return render(request, "profissionais/listar_profissionais.html", {"profissionais": profissionais})


def cadastrar_profissional(request):
    if request.method == "POST":
        senha = request.POST.get("senha") or ""
        email = request.POST["email"]
        user = User.objects.create_user(username=email, email=email, password=senha)
        profissional = ProfissionalSaude.objects.create(
            user=user,
            nome=request.POST["nome"],
            email=email,
            especialidade=request.POST["especialidade"],
            crm=request.POST.get("crm", ""),
        )
        auth_login(request, user)
        return redirect("area_profissional")
    return render(request, "profissionais/cadastrar_profissional.html")


def login_profissional(request):
    if request.method == "POST":
        email = request.POST.get("email")
        senha = request.POST.get("senha")
        user = authenticate(request, username=email, password=senha)
        if user and hasattr(user, "profissional"):
            auth_login(request, user)
            return redirect("area_profissional")
        messages.error(request, "Email ou senha inválidos.")
    return render(request, "profissionais/login_profissional.html")


def logout_profissional(request):
    auth_logout(request)
    return redirect("login_profissional")


def _profissional_logado(request):
    """Retorna o perfil de profissional do usuário logado ou None."""
    if not request.user.is_authenticated:
        return None
    return getattr(request.user, "profissional", None)


@login_required(login_url="login_profissional")
def emitir_receita(request):
    profissional_logado = _profissional_logado(request)
    if not profissional_logado:
        return redirect("login_profissional")
    profissionais = [profissional_logado]
    pacientes = Paciente.objects.all()
    if request.method == "POST":
        ReceitaDigital.objects.create(
            profissional_id=profissional_logado.id,
            paciente_id=request.POST["paciente"],
            texto=request.POST["texto"],
        )
        messages.success(request, "Receita emitida com sucesso.")
        return redirect("area_profissional")
    return render(
        request,
        "profissionais/emitir_receita.html",
        {"profissionais": profissionais, "pacientes": pacientes},
    )


@login_required(login_url="login_profissional")
def area_profissional(request):
    profissional_logado = _profissional_logado(request)
    if not profissional_logado:
        return redirect("login_profissional")
    consultas = (
        Consulta.objects.select_related("paciente", "profissional")
        .filter(profissional=profissional_logado)
        .order_by("data_horario")
    )
    receitas = ReceitaDigital.objects.select_related("paciente").filter(profissional=profissional_logado)
    contexto = {"profissional": profissional_logado, "consultas": consultas, "receitas": receitas}
    return render(request, "profissionais/area_profissional.html", contexto)


@login_required(login_url="login_profissional")
def aceitar_consulta(request, consulta_id):
    profissional_logado = _profissional_logado(request)
    if not profissional_logado:
        return redirect("login_profissional")
    consulta = get_object_or_404(Consulta, id=consulta_id, profissional=profissional_logado)
    consulta.status = Consulta.STATUS_ACEITA
    consulta.cancelada = False
    consulta.save()
    return redirect("area_profissional")


@login_required(login_url="login_profissional")
def recusar_consulta(request, consulta_id):
    profissional_logado = _profissional_logado(request)
    if not profissional_logado:
        return redirect("login_profissional")
    consulta = get_object_or_404(Consulta, id=consulta_id, profissional=profissional_logado)
    consulta.status = Consulta.STATUS_RECUSADA
    consulta.cancelada = True
    consulta.save()
    return redirect("area_profissional")


@login_required(login_url="login_profissional")
def remarcar_consulta(request, consulta_id):
    profissional_logado = _profissional_logado(request)
    if not profissional_logado:
        return redirect("login_profissional")
    consulta = get_object_or_404(Consulta, id=consulta_id, profissional=profissional_logado)
    nova_data = request.POST.get("nova_data")
    if nova_data:
        nova_dt = datetime.fromisoformat(nova_data)
        consulta.data_horario = timezone.make_aware(nova_dt) if timezone.is_naive(nova_dt) else nova_dt
        consulta.status = Consulta.STATUS_PENDENTE
        consulta.cancelada = False
        consulta.save()
    return redirect("area_profissional")
