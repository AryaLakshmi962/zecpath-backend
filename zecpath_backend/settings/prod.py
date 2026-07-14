"""
Production settings. Loaded when DJANGO_SETTINGS_MODULE=zecpath_backend.settings.prod
Secrets and hosts are required from the environment — the app will refuse to
start if DJANGO_SECRET_KEY or DJANGO_ALLOWED_HOSTS are missing, which is what
we want in production.
"""

from .base import *  # noqa: F401,F403

DEBUG = False

# ALLOWED_HOSTS must be set explicitly via the environment in production.
if not ALLOWED_HOSTS:
    raise Exception("DJANGO_ALLOWED_HOSTS must be set in production.")

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "WARNING"},
}
