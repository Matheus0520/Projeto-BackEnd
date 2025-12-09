from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="ProfissionalSaude",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("especialidade", models.CharField(max_length=80)),
                ("crm", models.CharField(blank=True, max_length=30)),
            ],
        ),
    ]
