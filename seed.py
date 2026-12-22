import os
import django

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "project.settings"
)

django.setup()

# Import models AFTER django.setup()
from main_app.models import Zaid


def seed():

    Zaid.objects.all().delete()

    Zaid.objects.create(
        name="Zaid (Base Form)",
        zaid_image="https://github.com/SEB-16-Bahrain/assets/blob/main/zaid-real-image.png?raw=true",
        is_public=True
    )

    Zaid.objects.create(
        name="Zaid AI",
        zaid_image="https://github.com/SEB-16-Bahrain/assets/blob/main/zaid-thoub-ai.png?raw=true",
        is_public=True
    )

    Zaid.objects.create(
        name="Zaid (Real) From behind",
        zaid_image="https://github.com/SEB-16-Bahrain/assets/blob/main/zaid-from-behind.png?raw=true",
        is_public=True
    )

    Zaid.objects.create(
        name="Zaid Zaitoon",
        zaid_image="https://github.com/SEB-16-Bahrain/assets/blob/main/zaid6.png?raw=true",
        is_public=True
    )

    Zaid.objects.create(
        name="Zaid Pirate",
        zaid_image="https://github.com/SEB-16-Bahrain/assets/blob/main/zaid-pirate.png?raw=true",
        is_public=True
    )

    Zaid.objects.create(
        name="Detective Zaid",
        zaid_image="https://github.com/SEB-16-Bahrain/assets/blob/main/detective-zaid.png?raw=true",
        is_public=True
    )

    Zaid.objects.create(
        name="Mr. Zaid",
        zaid_image="https://github.com/SEB-16-Bahrain/assets/blob/main/Zaidster-beast.png?raw=true",
        is_public=True
    )

    print("Database seeded!")


if __name__ == "__main__":
    seed()