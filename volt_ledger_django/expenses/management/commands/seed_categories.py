from django.core.management.base import BaseCommand
from expenses.models import Category

class Command(BaseCommand):
    help = 'Create the default expense categories.'
    def handle(self, *args, **options):
        defaults = [
            ('Food', '#ffb454'), ('Transport', '#58c7fa'), ('Rent', '#a78bfa'),
            ('Bills', '#fb7185'), ('Shopping', '#f472b6'), ('Health', '#34d399'),
            ('Entertainment', '#facc15'), ('Other', '#94a3b8'),
        ]
        for name, color in defaults:
            Category.objects.get_or_create(name=name, defaults={'color': color})
        self.stdout.write(self.style.SUCCESS('Default categories are ready.'))
