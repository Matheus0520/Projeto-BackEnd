from django.conf import settings
from django.db import models


class ProfissionalSaude(models.Model):
    # Liga o profissional ao usuário de autenticação
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profissional",
        null=True,
        blank=True,
    )
    nome = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    especialidade = models.CharField(max_length=80)
    crm = models.CharField(max_length=30, blank=True)
    senha = models.CharField(max_length=128, blank=True)  # legado; auth agora usa User

    def __str__(self):
        return f"{self.nome} ({self.especialidade})"


class ReceitaDigital(models.Model):
    profissional = models.ForeignKey(ProfissionalSaude, on_delete=models.CASCADE, related_name="receitas")
    paciente = models.ForeignKey("pacientes.Paciente", on_delete=models.CASCADE, related_name="receitas")
    texto = models.TextField()
    emitida_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Receita para {self.paciente.nome}"
