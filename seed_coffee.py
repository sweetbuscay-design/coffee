from django.core.management.base import BaseCommand
from Coffee.models import Coffee


class Command(BaseCommand):
    help = 'Seed the database with coffee menu items'

    def handle(self, *args, **options):
        menu = {
            'Hot Coffee': [
                'Americano',
                'Cappucino',
                'Latte',
                'Mocha',
                'Flat White',
            ],
            'Ice Coffee': [
                'Iced Americano',
                'Iced Latte',
                'Iced Mocha',
                'Cold Brew',
                'Iced Caramel Macciato',
            ]
        }

        sizes = [
            ('Small', 39),
            ('Medium', 49),
            ('Large', 59),
        ]

        created = 0
        for category, items in menu.items():
            for name in items:
                for size_name, price in sizes:
                    full_name = f"{name} ({size_name})"
                    obj, created_flag = Coffee.objects.get_or_create(
                        name=full_name,
                        defaults={'description': category, 'price': price, 'size': size_name}
                    )
                    if created_flag:
                        created += 1
        self.stdout.write(self.style.SUCCESS(f'Created {created} coffee items'))
