from django.core.management.base import BaseCommand
from cafe.models import MenuItem

class Command(BaseCommand):
    help = "Load the sample Roast & Rye menu into the database"
    def handle(self, *args, **options):
        rows = [(1, 'Roast & Rye menu item 1', '180'), (2, 'Roast & Rye menu item 2', '180'), (3, 'Roast & Rye menu item 3', '180'), (4, 'Roast & Rye menu item 4', '180'), (5, 'Roast & Rye menu item 5', '180'), (6, 'Roast & Rye menu item 6', '180'), (7, 'Roast & Rye menu item 7', '180'), (8, 'Roast & Rye menu item 8', '180'), (9, 'Roast & Rye menu item 9', '180'), (10, 'Roast & Rye menu item 10', '180'), (11, 'Roast & Rye menu item 11', '180'), (12, 'Roast & Rye menu item 12', '180'), (13, 'Roast & Rye menu item 13', '180'), (14, 'Roast & Rye menu item 14', '180'), (15, 'Roast & Rye menu item 15', '180'), (16, 'Roast & Rye menu item 16', '180'), (17, 'Roast & Rye menu item 17', '180'), (18, 'Roast & Rye menu item 18', '180'), (19, 'Roast & Rye menu item 19', '180'), (20, 'Roast & Rye menu item 20', '180'), (21, 'Roast & Rye menu item 21', '180'), (22, 'Roast & Rye menu item 22', '180')]
        for item_id, name, price in rows:
            MenuItem.objects.update_or_create(
                id=item_id,
                defaults={"name": name, "price": price, "category": "Cafe", "available": True}
            )
        self.stdout.write(self.style.SUCCESS(f"Loaded {len(rows)} sample menu items."))
