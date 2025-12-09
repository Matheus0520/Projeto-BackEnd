from django.conf import settings
from django.db import models


class Paciente(models.Model):
    # Liga Paciente ao usuário de autenticação padrão do Django
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="paciente", null=True, blank=True
    )
    nome = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20, blank=True)
    data_nascimento = models.DateField(null=True, blank=True)
    senha = models.CharField(max_length=128, blank=True)  # legado; auth agora usa User

    def __str__(self):
        return self.nome


class Prontuario(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name="prontuarios")
    descricao = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prontuario de {self.paciente.nome}"


class Consulta(models.Model):
    PRESENCIAL = "presencial"
    TELE = "teleconsulta"
    TIPO_CHOICES = [(PRESENCIAL, "Presencial"), (TELE, "Teleconsulta")]
    STATUS_PENDENTE = "pendente"
    STATUS_ACEITA = "aceita"
    STATUS_RECUSADA = "recusada"
    STATUS_CHOICES = [
        (STATUS_PENDENTE, "Pendente"),
        (STATUS_ACEITA, "Aceita"),
        (STATUS_RECUSADA, "Recusada"),
    ]

    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name="consultas")
    profissional = models.ForeignKey(
        "profissionais.ProfissionalSaude", on_delete=models.CASCADE, related_name="consultas"
    )
    data_horario = models.DateTimeField()
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default=PRESENCIAL)
    observacoes = models.TextField(blank=True)
    cancelada = models.BooleanField(default=False)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default=STATUS_PENDENTE)

    def __str__(self):
        return f"{self.paciente.nome} com {self.profissional.nome} em {self.data_horario:%d/%m %H:%M}"


class Notificacao(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name="notificacoes")
    mensagem = models.CharField(max_length=200)
    enviada_em = models.DateTimeField(auto_now_add=True)
    lida = models.BooleanField(default=False)

    def __str__(self):
        return f"Notificação para {self.paciente.nome}"
