import csv
from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify


class Command(BaseCommand):
    def handle(self, *args, **options):
        # файл phones.csv лежит рядом с manage.py
        with open('phones.csv', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')

            for row in reader:
                phone = Phone()
                phone.id = row['id']
                phone.name = row['name']
                phone.price = row['price']
                phone.image = row['image']
                phone.release_date = row['release_date']
                phone.lte_exists = row['lte_exists']
                phone.slug = slugify(row['name'])

                phone.save()

        self.stdout.write(self.style.SUCCESS('Импорт завершён'))