import json
from pathlib import Path
from django.core.management.base import BaseCommand
from django.db import transaction
from portfolio.models import Profile, Project, Experience, SkillGroup
class Command(BaseCommand):
    help = 'Populate empty sections with the original portfolio data.'
    @transaction.atomic
    def handle(self, *args, **options):
        data = json.loads((Path(__file__).resolve().parents[2]/'seed.json').read_text())
        for model, rows in [(Profile,[data['profile']]),(Project,data['work']),(Experience,data['experience']),(SkillGroup,data['skills'])]:
            if not model.objects.exists():
                model.objects.bulk_create([model(**row) for row in rows])
        self.stdout.write(self.style.SUCCESS('Portfolio seeded'))
