import random
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone

from jobs.models import Job


class Command(BaseCommand):
    help = "Seed jobs for a specific user."

    def add_arguments(self, parser):
        parser.add_argument("--user-id", type=int, default=1)
        parser.add_argument("--count", type=int, default=50)

    def handle(self, *args, **options):
        user_id = options["user_id"]
        count = options["count"]

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            self.stderr.write(self.style.ERROR(f"User with id={user_id} not found."))
            return

        titles = [
            "Frontend Engineer",
            "Backend Developer",
            "Full Stack Engineer",
            "DevOps Engineer",
            "QA Automation Engineer",
            "Product Designer",
            "Data Analyst",
            "ML Engineer",
            "Mobile Developer",
            "Cloud Architect",
        ]
        companies = [
            "Aurora Labs",
            "CloudForge",
            "Skyline Ops",
            "Northwind Studio",
            "BluePeak Systems",
            "NeonWorks",
            "PulseStack",
            "VertexSoft",
            "NovaEdge",
            "HorizonAI",
        ]
        locations = [
            "Remote",
            "New York, NY",
            "San Francisco, CA",
            "Austin, TX",
            "Seattle, WA",
            "Chicago, IL",
            "Denver, CO",
            "Boston, MA",
            "Los Angeles, CA",
            "Miami, FL",
        ]
        statuses = ["open", "in_progress", "closed"]

        created = 0
        now = timezone.now()

        for i in range(count):
            title = random.choice(titles)
            company = random.choice(companies)
            location = random.choice(locations)
            status = random.choice(statuses)
            salary = Decimal(random.randrange(60000, 140000, 2500))

            Job.objects.create(
                title=f"{title} #{i + 1}",
                description=(
                    f"We are hiring a {title} to join {company}. "
                    "You will build features, collaborate with the team, and ship fast."
                ),
                company=company,
                location=location,
                salary=salary,
                status=status,
                created_by=user,
                created_at=now,
                updated_at=now,
            )
            created += 1

        self.stdout.write(self.style.SUCCESS(f"Created {created} jobs for user id={user_id}."))
