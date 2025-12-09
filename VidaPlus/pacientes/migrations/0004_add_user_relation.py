from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("pacientes", "0003_auth_fields"),
    ]

    operations = [
        migrations.AddField(
            model_name="paciente",
            name="user",
            field=models.OneToOneField(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="paciente",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
