# regions/management/commands/seed_regions.py
from django.core.management.base import BaseCommand
from apps.base.models import Oblast, Raion, Aiyl, Village

class Command(BaseCommand):
    help = "Seed test regions"

    def handle(self, *args, **options):
        Oblast.objects.all().delete()
        Raion.objects.all().delete()
        Aiyl.objects.all().delete()
        Village.objects.all().delete()

        o1 = Oblast.objects.create(title="Чүй", image="https://example.com/imgs/chui.jpg")
        o2 = Oblast.objects.create(title="Ош", image="https://example.com/imgs/osh.jpg")

        r1 = Raion.objects.create(oblast=o1, text="Аламудун")
        r2 = Raion.objects.create(oblast=o1, text="Москон")
        r3 = Raion.objects.create(oblast=o2, text="Ноокат")

        a1 = Aiyl.objects.create(raion=r1, subtext="Айыл-аймак 1")
        a2 = Aiyl.objects.create(raion=r1, subtext="Айыл-аймак 2")
        a3 = Aiyl.objects.create(raion=r3, subtext="Айыл-аймак Ош")

        Village.objects.create(aiyl=a1, aiyl_name="Кенд 1")
        Village.objects.create(aiyl=a1, aiyl_name="Кенд 2")
        Village.objects.create(aiyl=a2, aiyl_name="Кенд A")
        Village.objects.create(aiyl=a3, aiyl_name="Кенд Ош")

        self.stdout.write(self.style.SUCCESS("Seeded regions"))
