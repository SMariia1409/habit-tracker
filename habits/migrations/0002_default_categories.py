from django.db import migrations

DEFAULTS = [
    ("Здоровье", "Спорт, сон, вода"),
    ("Учёба", "Чтение, курсы, языки"),
    ("Финансы", "Бюджет и накопления"),
    ("Другое", "Прочие привычки"),
]


def create_categories(apps, schema_editor):
    Category = apps.get_model("habits", "Category")
    for name, desc in DEFAULTS:
        Category.objects.get_or_create(name=name, defaults={"description": desc})


class Migration(migrations.Migration):

    dependencies = [("habits", "0001_initial")]

    operations = [migrations.RunPython(create_categories, migrations.RunPython.noop)]
