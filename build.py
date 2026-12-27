"""Runs during each Vercel build: creates the tables and the first login."""
import os

import django
from django.core.management import call_command

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "attendance_project.settings")

if not os.environ.get("DATABASE_URL"):
    raise SystemExit("DATABASE_URL is not set. Connect a Postgres database in Vercel first.")

django.setup()
call_command("migrate", interactive=False)

username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
if username and password:
    from django.contrib.auth.models import User

    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(username, "", password)
