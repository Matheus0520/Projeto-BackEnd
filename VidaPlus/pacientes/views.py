from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from profissionais.models import ProfissionalSaude, ReceitaDigital

from .models import Consulta, Notificacao, Paciente, Prontuario


def home(request):
    # Tela antiga permanece acessível, mas não é mais a home do site (rota /)
    return render(request, "pacientes/home.html")


def cadastrar_paciente(request):
    if request.method == "POST":
        senha = request.POST.get("senha") or ""
        email = request.POST.get("email")
        # Cria usuário do Django para autenticação
        user = User.objects.create_user(username=email, email=email, password=senha)
        paciente = Paciente.objects.create(
            user=user,
            nome=request.POST["nome"],
            email=email,
            telefone=request.POST.get("telefone", ""),
            data_nascimento=request.POST.get("data_nascimento") or None,
        )
        auth_login(request, user)
        return redirect("area_paciente")
    return render(request, "pacientes/cadastrar_paciente.html")


def login_paciente(request):
    if request.method == "POST":
        email = request.POST.get("email")
        senha = request.POST.get("senha")
        user = authenticate(request, username=email, password=senha)
        if user and hasattr(user, "paciente"):
            auth_login(request, user)
            return redirect("area_paciente")
        messages.error(request, "Email ou senha inválidos.")
    return render(request, "pacientes/login_paciente.html")


def _paciente_logado(request):
    """Retorna o perfil de paciente do usuário logado ou None."""
    if not request.user.is_authenticated:
        return None
    return getattr(request.user, "paciente", None)


def logout_paciente(request):
    auth_logout(request)
    return redirect("login_paciente")


@login_required(login_url="login_paciente")
def listar_consultas(request):
    paciente_logado = _paciente_logado(request)
    if not paciente_logado:
        return redirect("login_paciente")
    consultas = Consulta.objects.select_related("paciente", "profissional").filter(paciente=paciente_logado)
    return render(request, "pacientes/listar_consultas.html", {"consultas": consultas})


@login_required(login_url="login_paciente")
def agendar_consulta(request):
    paciente_logado = _paciente_logado(request)
    if not paciente_logado:
        return redirect("login_paciente")
    pacientes = [paciente_logado]
    profissionais = ProfissionalSaude.objects.all()
    if request.method == "POST":
        Consulta.objects.create(
            paciente_id=paciente_logado.id,
            profissional_id=request.POST["profissional"],
            data_horario=request.POST["data_horario"],
            tipo=request.POST["tipo"],
            observacoes=request.POST.get("observacoes", ""),
        )
        return redirect("area_paciente")
    return render(
        request,
        "pacientes/agendar_consulta.html",
        {"pacientes": pacientes, "profissionais": profissionais, "paciente_logado": paciente_logado},
    )


@login_required(login_url="login_paciente")
def cancelar_consulta(request, consulta_id):
    paciente_logado = _paciente_logado(request)
    if not paciente_logado:
        return redirect("login_paciente")
    consulta = get_object_or_404(Consulta, id=consulta_id, paciente=paciente_logado)
    consulta.cancelada = True
    consulta.save()
    Notificacao.objects.create(
        paciente=consulta.paciente,
        mensagem=f"Sua consulta em {consulta.data_horario:%d/%m %H:%M} foi cancelada.",
    )
    return redirect("area_paciente")


@login_required(login_url="login_paciente")
def historico_paciente(request, paciente_id):
    paciente = get_object_or_404(Paciente, id=paciente_id, user=request.user)
    prontuarios = paciente.prontuarios.order_by("-criado_em")
    consultas = paciente.consultas.order_by("-data_horario")
    return render(
        request,
        "pacientes/historico_paciente.html",
        {"paciente": paciente, "prontuarios": prontuarios, "consultas": consultas},
    )


@login_required(login_url="login_paciente")
def area_paciente(request):
    paciente_logado = _paciente_logado(request)
    if not paciente_logado:
        return redirect("login_paciente")
    consultas = (
        Consulta.objects.select_related("profissional")
        .filter(paciente=paciente_logado)
        .order_by("-data_horario")
    )
    prontuarios = paciente_logado.prontuarios.order_by("-criado_em")
    notificacoes = paciente_logado.notificacoes.order_by("-enviada_em")
    receitas = ReceitaDigital.objects.select_related("profissional", "paciente").filter(paciente=paciente_logado)
    contexto = {
        "paciente": paciente_logado,
        "consultas": consultas,
        "prontuarios": prontuarios,
        "notificacoes": notificacoes,
        "receitas": receitas,
    }
    return render(request, "pacientes/area_paciente.html", contexto)
