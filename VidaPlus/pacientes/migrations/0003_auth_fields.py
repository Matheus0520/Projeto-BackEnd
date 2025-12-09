from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("pacientes", "0002_other_models"),
    ]

    operations = [
        migrations.AddField(
            model_name="consulta",
            name="status",
            field=models.CharField(
                choices=[("pendente", "Pendente"), ("aceita", "Aceita"), ("recusada", "Recusada")],
                default="pendente",
                max_length=15,
            ),
        ),
        migrations.AddField(
            model_name="paciente",
            name="senha",
            field=models.CharField(blank=True, max_length=128),
        ),
    ]
