# customers/migrations/0001_initial.py
from django.db import migrations, models
import uuid

class Migration(migrations.Migration):
    initial = True

    dependencies = []   # list of migrations this depends on

    operations = [
        migrations.CreateModel(
            name="Customer",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False,
                                        primary_key=True, serialize=False)),
                ("tenant_id", models.UUIDField(db_index=True)),
                ("first_name", models.CharField(max_length=100)),
                ("phone", models.CharField(max_length=20)),
                # ... more fields ...
            ],
        ),
    ]
