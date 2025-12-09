from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("profissionais", "0002_receitadigital"),
    ]

    operations = [
        migrations.AddField(
            model_name="profissionalsaude",
            name="senha",
            field=models.CharField(blank=True, max_length=128),
        ),
    ]
