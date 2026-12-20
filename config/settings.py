"""
Django settings for the Afaq ERP project.

All secrets and environment-specific values come from the .env file
(see .env.example). Nothing secret is hard-coded here.
"""

from pathlib import Path

import environ

BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env(
    DEBUG=(bool, False),
    ALLOWED_HOSTS=(list, []),
)
environ.Env.read_env(BASE_DIR / ".env")

SECRET_KEY = env("SECRET_KEY")
COMPANY_NAME = env("COMPANY_NAME", default="AFAQ ALSIYANAH ALDAWLIYAH EST")
# Seller details printed on tax invoices and encoded in the ZATCA QR code.
# Replace the placeholders with the company's real registration data in .env.
COMPANY_NAME_AR = env("COMPANY_NAME_AR", default="مؤسسة آفاق الصيانة الدولية")
COMPANY_VAT_NUMBER = env("COMPANY_VAT_NUMBER", default="300000000000003")
COMPANY_CR_NUMBER = env("COMPANY_CR_NUMBER", default="")
COMPANY_ADDRESS = env("COMPANY_ADDRESS", default="Riyadh, Saudi Arabia")
# Structured Saudi National Address of the seller, required in ZATCA Phase 2 XML (BR-KSA-09/37/66).
COMPANY_STREET = env("COMPANY_STREET", default="")
COMPANY_BUILDING_NO = env("COMPANY_BUILDING_NO", default="")
COMPANY_DISTRICT = env("COMPANY_DISTRICT", default="")
COMPANY_CITY = env("COMPANY_CITY", default="Riyadh")
COMPANY_POSTAL_CODE = env("COMPANY_POSTAL_CODE", default="")
# Printed on work contracts: unified national number, phone and the person who signs for the company.
COMPANY_UNIFIED_NUMBER = env("COMPANY_UNIFIED_NUMBER", default="")
COMPANY_PHONE = env("COMPANY_PHONE", default="")
COMPANY_REPRESENTATIVE = env("COMPANY_REPRESENTATIVE", default="")
COMPANY_REPRESENTATIVE_AR = env("COMPANY_REPRESENTATIVE_AR", default="")
# Static path of the logo printed on invoices, statements and payslips ("" = no logo).
COMPANY_LOGO = env("COMPANY_LOGO", default="img/company_logo.png")
# ZATCA Phase 2: signing-key curve (secp256k1, as ZATCA's SDK) and the reason code for 0% VAT lines (§11.2.4).
ZATCA_CURVE = env("ZATCA_CURVE", default="secp256k1")
ZATCA_ZERO_RATE_REASON = env("ZATCA_ZERO_RATE_REASON", default="VATEX-SA-33")
# ZATCA API base address per environment. Empty = not configured (nothing is sent). Take them from the
# developer portal's Swagger page — they are not printed in the user manual.
ZATCA_API_URLS = {
    "sandbox": env("ZATCA_SANDBOX_URL", default=""),
    "simulation": env("ZATCA_SIMULATION_URL", default=""),
    "production": env("ZATCA_PRODUCTION_URL", default=""),
}
# Onboarding CSR (Security standard Table 1): branch name, National Address short address, industry,
# and the document types the unit issues ("TSCZ" flags: 1100 = standard + simplified).
# Taxpayer name exactly as registered for VAT (the Fatoora account); default: the company name.
ZATCA_ORGANIZATION_NAME = env("ZATCA_ORGANIZATION_NAME", default="")
ZATCA_BRANCH = env("ZATCA_BRANCH", default=COMPANY_NAME)
ZATCA_LOCATION = env("ZATCA_LOCATION", default="")
ZATCA_INDUSTRY = env("ZATCA_INDUSTRY", default="Maintenance services")
ZATCA_INVOICE_TYPES = env("ZATCA_INVOICE_TYPES", default="1100")
# Sign and send an invoice to ZATCA as soon as it is issued (only while an onboarded unit is in use).
ZATCA_AUTO_SEND = env.bool("ZATCA_AUTO_SEND", default=True)
INVOICE_PAYMENT_TERMS_DAYS = env.int("INVOICE_PAYMENT_TERMS_DAYS", default=30)
DEBUG = env("DEBUG")
ALLOWED_HOSTS = env("ALLOWED_HOSTS")


# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party
    "simple_history",
    # Local apps
    "core",
    "hr",
    "payroll",
    "expenses",
    "customers",
    "jobs",
    "invoicing",
    "security",
    "leave",
    "dataimport",
    "backups",
    "loans",
    "zatca",
    "contracts",
    "service_contracts",
    "quotations",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    # Serves the collected static files when Waitress runs without Nginx (Windows server).
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "security.middleware.IdleTimeoutMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "simple_history.middleware.HistoryRequestMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.navigation",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# Database (PostgreSQL only)

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("DB_NAME"),
        "USER": env("DB_USER"),
        "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST", default="localhost"),
        "PORT": env("DB_PORT", default="5432"),
    }
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# Password validation

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 10}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
    {"NAME": "security.validators.LettersAndDigitsValidator"},
]


# Internationalization (English + Arabic, Saudi time)

LANGUAGE_CODE = "en"
LANGUAGES = [
    ("en", "English"),
    ("ar", "العربية"),
]
LOCALE_PATHS = [BASE_DIR / "locale"]
FORMAT_MODULE_PATH = "config.formats"

TIME_ZONE = "Asia/Riyadh"
USE_I18N = True
USE_TZ = True


# Static files

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    # Adds gzip copies at collectstatic so WhiteNoise can send smaller files.
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}

# `manage.py serve` (Waitress): the web server on a Windows server without Docker.
SERVE_HOST = env("SERVE_HOST", default="0.0.0.0")
SERVE_PORT = env.int("SERVE_PORT", default=8000)
SERVE_THREADS = env.int("SERVE_THREADS", default=8)

# Errors go to the console; on Windows start.ps1 writes that to logs\web.log.
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"django": {"handlers": ["console"], "level": "WARNING"}},
}

# Uploaded files (receipts). Deliberately NOT served under a public URL;
# downloads go through permission-checked views.
MEDIA_ROOT = Path(env("MEDIA_ROOT", default=str(BASE_DIR / "media")))

# Backups (`manage.py backup`). Copy BACKUP_DIR to another disk / NAS / cloud.
BACKUP_DIR = Path(env("BACKUP_DIR", default="") or BASE_DIR / "backups_data")
BACKUP_KEEP = env.int("BACKUP_KEEP", default=14)
BACKUP_WARN_HOURS = env.int("BACKUP_WARN_HOURS", default=36)   # dashboard warning for staff
PG_BIN_DIR = env("PG_BIN_DIR", default="")

# Loans: all loan deductions in one payslip are capped at this % of the fixed wage (Art. 92).
LOAN_MAX_DEDUCTION_PERCENT = env.int("LOAN_MAX_DEDUCTION_PERCENT", default=10)   # e.g. C:/Program Files/PostgreSQL/18/bin (blank = PATH)


# Authentication

LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "home"
LOGOUT_REDIRECT_URL = "login"
# Refuses locked-out usernames/IPs (security.services) on every login form, incl. admin.
AUTHENTICATION_BACKENDS = ["security.backends.LockoutModelBackend"]


# Sessions

SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_COOKIE_AGE = 8 * 60 * 60                 # one working day at most
SESSION_COOKIE_HTTPONLY = True
SESSION_IDLE_MINUTES = env.int("SESSION_IDLE_MINUTES", default=30)   # security.middleware


# Security headers (always on)

X_FRAME_OPTIONS = "DENY"
SECURE_REFERRER_POLICY = "same-origin"
SECURE_CONTENT_TYPE_NOSNIFF = True

# HTTPS: turn on in .env once the server has a certificate (Nginx terminates TLS).
HTTPS = env.bool("HTTPS", default=False)
SECURE_SSL_REDIRECT = HTTPS
SESSION_COOKIE_SECURE = HTTPS
CSRF_COOKIE_SECURE = HTTPS
SECURE_HSTS_SECONDS = 31536000 if HTTPS else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = HTTPS
SECURE_HSTS_PRELOAD = HTTPS
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https") if HTTPS else None
CSRF_TRUSTED_ORIGINS = [f"https://{host}" for host in ALLOWED_HOSTS] if HTTPS else []

# A less guessable admin address keeps automated scanners away from the admin login.
ADMIN_URL = env("ADMIN_URL", default="admin/")


# Email: SMTP when EMAIL_HOST is set (production), console output otherwise.

# (A module-level EMAIL_HOST name is not allowed next to MAILERS in Django 6.1.)
_smtp_host = env("EMAIL_HOST", default="")
if _smtp_host:
    MAILERS = {
        "default": {
            "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
            "OPTIONS": {
                "host": _smtp_host,
                "port": env.int("EMAIL_PORT", default=587),
                "username": env("EMAIL_USER", default=""),
                "password": env("EMAIL_PASSWORD", default=""),
                "use_tls": env.bool("EMAIL_USE_TLS", default=True),
            },
        },
    }
else:
    MAILERS = {"default": {"BACKEND": "django.core.mail.backends.console.EmailBackend"}}
