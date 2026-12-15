"""Production web server for a Windows server without Docker:
`python manage.py serve` runs Waitress (Gunicorn does not run on Windows).

Started at boot by deploy/windows/start.ps1; static files are served by
WhiteNoise, so no Nginx is needed on the office network."""

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from waitress import serve


class Command(BaseCommand):
    help = "Run the production web server (Waitress)."

    def add_arguments(self, parser):
        parser.add_argument("--host", default=settings.SERVE_HOST,
                            help="Address to listen on (default: SERVE_HOST).")
        parser.add_argument("--port", type=int, default=settings.SERVE_PORT,
                            help="Port (default: SERVE_PORT).")
        parser.add_argument("--threads", type=int, default=settings.SERVE_THREADS,
                            help="Worker threads (default: SERVE_THREADS).")

    def handle(self, *args, host, port, threads, **options):
        if settings.DEBUG:
            raise CommandError("DEBUG is on: debug pages would show settings and code to the "
                               "whole network. Set DEBUG=False in .env.")
        from config.wsgi import application

        self.stdout.write(f"Afaq ERP on http://{host}:{port}/ ({threads} threads)", ending="\n")
        self.stdout.flush()
        serve(application, host=host, port=port, threads=threads, ident="AfaqERP")
