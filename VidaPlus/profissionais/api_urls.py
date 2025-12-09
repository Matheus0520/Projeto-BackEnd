from django.urls import path
from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import ProfissionalSaude, ReceitaDigital
from .serializers import ProfissionalSerializer, ReceitaSerializer


class ProfissionalListCreate(generics.ListCreateAPIView):
    queryset = ProfissionalSaude.objects.all()
    serializer_class = ProfissionalSerializer
    permission_classes = [AllowAny]


class ProfissionalDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProfissionalSaude.objects.all()
    serializer_class = ProfissionalSerializer
    permission_classes = [AllowAny]


class ReceitaListCreate(generics.ListCreateAPIView):
    queryset = ReceitaDigital.objects.select_related("profissional", "paciente")
    serializer_class = ReceitaSerializer
    permission_classes = [AllowAny]


urlpatterns = [
    path("profissionais/", ProfissionalListCreate.as_view()),
    path("profissionais/<int:pk>/", ProfissionalDetail.as_view()),
    path("receitas/", ReceitaListCreate.as_view()),
]
