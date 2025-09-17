"""
ASGI config for djangoblog project.

Exposes the ASGI callable as a module-level variable named `application`.
This is used by ASGI servers like Daphne or Uvicorn to serve your project.
"""

import os
from django.core.asgi import get_asgi_application

# Set the default Django settings module for the ASGI application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoblog.settings')

# Create the ASGI application
application = get_asgi_application()
