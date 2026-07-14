"""
Development settings. Loaded when DJANGO_SETTINGS_MODULE=zecpath_backend.settings.dev
(this is the default used by manage.py locally).
"""

from .base import *  # noqa: F401,F403

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# Verbose logging is handy in development; keep production quieter (see prod.py).
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "DEBUG"},
}
