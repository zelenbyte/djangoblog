"""
WSGI config for djangoblog project.

Exposes the WSGI callable as a module-level variable named `application`.
Used by WSGI servers like Gunicorn or uWSGI to serve your project.
"""

import os
from django.core.wsgi import get_wsgi_application

# Set the default Django settings module for the WSGI application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoblog.settings')

# Create the WSGI application
application = get_wsgi_application()
