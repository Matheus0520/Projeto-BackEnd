from django.urls import path
from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Consulta, Paciente
from .serializers import ConsultaSerializer, PacienteSerializer


class PacienteListCreate(generics.ListCreateAPIView):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = [AllowAny]


class PacienteDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = [AllowAny]


class ConsultaListCreate(generics.ListCreateAPIView):
    queryset = Consulta.objects.select_related("paciente", "profissional")
    serializer_class = ConsultaSerializer
    permission_classes = [AllowAny]


urlpatterns = [
    path("pacientes/", PacienteListCreate.as_view()),
    path("pacientes/<int:pk>/", PacienteDetail.as_view()),
    path("consultas/", ConsultaListCreate.as_view()),
]
