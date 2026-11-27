import json

from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction

from medicines.models import Medicine


class Command(BaseCommand):
    help = 'Import medicines from medicines.json file into the database'

    def handle(self, *args, **kwargs):
        if Medicine.objects.exists():
            self.stdout.write(self.style.WARNING('Medicines already exist. Skipping import.'))
            return

        file_path = settings.BASE_DIR / 'medicines.json'

        self.stdout.write(self.style.SUCCESS(f'Reading {file_path}...'))

        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'Error: {file_path} not found! Please make sure the file is in the root directory.'))
            return
        except json.JSONDecodeError:
            self.stdout.write(self.style.ERROR(f'Error: {file_path} is not a valid JSON file.'))
            return

        medicines_to_create = []
        total_items = len(data)

        self.stdout.write(self.style.WARNING(f'Found {total_items} medicines. Preparing to import...'))

        for index, item in enumerate(data, start=1):
            med = Medicine(
                name=item.get('name') or "Unknown Medicine",
                generic_name=item.get('generic_name') or "",
                manufacturer=item.get('manufacturer') or "",
                strength=item.get('strength') or "",
                dosage_form=item.get('dosage_form') or "",
                unit_size=item.get('unit_size') or "",
                price=item.get('price') or 0.00,
                unit_price=item.get('unit_price') or 0.00,
                stock=0
            )
            medicines_to_create.append(med)

            if index % 2000 == 0:
                self.stdout.write(f'Processed {index} items...')

        self.stdout.write(self.style.WARNING('Saving all data to MySQL database. Please wait...'))

        try:
            with transaction.atomic():
                Medicine.objects.bulk_create(medicines_to_create, batch_size=1000)

            self.stdout.write(self.style.SUCCESS(f'✅ Successfully imported {total_items} medicines!'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Failed to import data. Error: {str(e)}'))