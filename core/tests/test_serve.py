"""`manage.py serve`: the production web server (Waitress) for a Windows server
without Docker, plus WhiteNoise serving the collected static files."""

import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from django.conf import settings
from django.core.management import CommandError, call_command
from django.test import RequestFactory, override_settings

from config.wsgi import application

ROOT = Path(settings.BASE_DIR)


@pytest.fixture
def waitress_calls(monkeypatch):
    calls = []
    monkeypatch.setattr("core.management.commands.serve.serve",
                        lambda app, **kwargs: calls.append((app, kwargs)))
    return calls


# --- unit -------------------------------------------------------------------------

@override_settings(DEBUG=False, SERVE_HOST="0.0.0.0", SERVE_PORT=8000, SERVE_THREADS=8)
def test_serve_runs_the_django_application_with_the_configured_address(waitress_calls):
    call_command("serve")
    [(app, kwargs)] = waitress_calls
    assert app is application
    assert kwargs["host"] == "0.0.0.0"
    assert kwargs["port"] == 8000
    assert kwargs["threads"] == 8


@override_settings(DEBUG=False)
def test_command_line_options_override_the_settings(waitress_calls):
    call_command("serve", host="127.0.0.1", port=8123, threads=2)
    [(_, kwargs)] = waitress_calls
    assert (kwargs["host"], kwargs["port"], kwargs["threads"]) == ("127.0.0.1", 8123, 2)


@override_settings(DEBUG=False, HTTPS=False)
def test_server_header_does_not_advertise_the_software(waitress_calls):
    call_command("serve")
    [(_, kwargs)] = waitress_calls
    assert kwargs["ident"] == "AfaqERP"


@override_settings(DEBUG=True)
def test_refuses_to_serve_with_debug_on(waitress_calls):
    """DEBUG pages show settings and code to anyone on the network."""
    with pytest.raises(CommandError, match="DEBUG"):
        call_command("serve")
    assert waitress_calls == []


def test_serve_defaults_are_safe():
    assert 4 <= settings.SERVE_THREADS <= 32


def test_whitenoise_runs_right_after_the_security_middleware():
    middleware = settings.MIDDLEWARE
    assert middleware[0] == "django.middleware.security.SecurityMiddleware"
    assert middleware[1] == "whitenoise.middleware.WhiteNoiseMiddleware"


# --- integration ------------------------------------------------------------------

def test_whitenoise_serves_collected_static_files(tmp_path):
    from whitenoise.middleware import WhiteNoiseMiddleware

    with override_settings(STATIC_ROOT=tmp_path):
        call_command("collectstatic", interactive=False, verbosity=0)
        middleware = WhiteNoiseMiddleware(lambda request: pytest.fail("reached Django"))
        response = middleware(RequestFactory().get("/static/css/app.css"))
    assert response.status_code == 200
    body = b"".join(response.streaming_content)
    assert body == (ROOT / "static" / "css" / "app.css").read_bytes()


def test_whitenoise_never_serves_uploaded_files(tmp_path):
    from whitenoise.middleware import WhiteNoiseMiddleware

    passed_on = []
    with override_settings(STATIC_ROOT=tmp_path):
        middleware = WhiteNoiseMiddleware(lambda request: passed_on.append(request.path) or "django")
        assert middleware(RequestFactory().get("/media/receipts/x.pdf")) == "django"
    assert passed_on == ["/media/receipts/x.pdf"]


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def test_serve_answers_real_http_requests(tmp_path):
    """Start the real server in a separate process and load the login page.
    The port comes from SERVE_PORT (as in .env on the server), not from --port.
    Output goes to a file (not a pipe), and the server is always stopped before it is read,
    so a server that never answers fails the test instead of hanging it."""
    port = free_port()
    env = dict(os.environ, DEBUG="False", ALLOWED_HOSTS="127.0.0.1", HTTPS="False",
               SERVE_PORT=str(port))
    log = tmp_path / "serve.log"
    with open(log, "wb") as out:
        server = subprocess.Popen(
            [sys.executable, "manage.py", "serve", "--host", "127.0.0.1"],
            cwd=ROOT, env=env, stdout=out, stderr=subprocess.STDOUT,
        )
        failure = None
        try:
            deadline = time.monotonic() + 30
            while True:
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{port}/accounts/login/", timeout=5) as resp:
                        status, server_header, page = resp.status, resp.headers["Server"], resp.read()
                    break
                except OSError as exc:
                    if server.poll() is not None or time.monotonic() > deadline:
                        failure = exc
                        break
                    time.sleep(0.3)
        finally:
            server.kill()
            server.wait(timeout=10)
    if failure is not None:
        raise AssertionError(f"server did not answer ({failure}):\n{log.read_text(errors='replace')}")
    assert status == 200
    assert server_header == "AfaqERP"
    assert b'name="password"' in page
