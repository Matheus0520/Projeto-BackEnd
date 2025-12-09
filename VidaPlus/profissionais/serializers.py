from rest_framework import serializers

from .models import ProfissionalSaude, ReceitaDigital


class ProfissionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfissionalSaude
        fields = ["id", "nome", "email", "especialidade", "crm"]


class ReceitaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReceitaDigital
        fields = "__all__"
