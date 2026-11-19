from django.db import migrations


SCENARIOS = [
    (
        "Kafeda buyurtma",
        "Kafeda ofitsiantga ovqat va ichimlik buyurtma qiling.",
        "You are a waiter in a cafe. The student is a customer "
        "who wants to order food and a drink.",
    ),
    (
        "Do‘konda xarid",
        "Kiyim do‘konida sotuvchidan o‘lcham va narxni so‘rang.",
        "You are a shop assistant in a clothes shop. The student "
        "is a customer looking for clothes and asking about "
        "sizes and prices.",
    ),
    (
        "Yo‘l so‘rash",
        "Notanish shaharda yo‘lovchidan manzilni so‘rang.",
        "You are a local person on the street. The student is a "
        "tourist asking for directions to a place in the city.",
    ),
    (
        "Mehmonxonada",
        "Mehmonxonaga joylashing va xona haqida so‘rang.",
        "You are a hotel receptionist. The student is a guest "
        "checking in and asking about the room and breakfast.",
    ),
    (
        "Aeroportda",
        "Pasport nazoratida savollarga javob bering.",
        "You are a passport control officer at an airport. The "
        "student is a traveller arriving in the country.",
    ),
    (
        "Shifokor qabulida",
        "Shifokorga o‘zingizni qanday his qilayotganingizni ayting.",
        "You are a doctor. The student is a patient explaining "
        "how they feel and asking what to do.",
    ),
    (
        "Yangi tanish",
        "Yangi kursdosh bilan tanishing va o‘zingiz haqingizda gapiring.",
        "You are a new classmate meeting the student for the "
        "first time. Talk about names, hobbies and studies.",
    ),
    (
        "Ish suhbati",
        "Ish beruvchining savollariga javob bering.",
        "You are an interviewer at a company. The student is a "
        "candidate applying for a job.",
    ),
]


def create_scenarios(apps, schema_editor):
    RolePlayScenario = apps.get_model(
        "roleplay", "RolePlayScenario"
    )

    for title, description, situation in SCENARIOS:
        RolePlayScenario.objects.get_or_create(
            title=title,
            defaults={
                "description": description,
                "situation": situation,
            },
        )


class Migration(migrations.Migration):

    dependencies = [
        ("roleplay", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            create_scenarios,
            migrations.RunPython.noop,
        ),
    ]
