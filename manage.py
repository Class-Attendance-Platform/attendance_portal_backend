#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver' and not any(a.startswith('--settings') for a in sys.argv):
        from django.conf import settings
        from django.core.management.commands.runserver import Command as runserver

        if settings.DEBUG:
            runserver.default_addr = '0.0.0.0'
            runserver.default_port = str(getattr(settings, 'PORT', 8000))
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
