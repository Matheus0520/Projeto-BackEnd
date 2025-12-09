from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("profissionais", "0003_add_senha"),
    ]

    operations = [
        migrations.AddField(
            model_name="profissionalsaude",
            name="user",
            field=models.OneToOneField(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="profissional",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
