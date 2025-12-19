"""
ASGI config for tutorial project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application

# Set the default settings module for the 'tutorial' project.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tutorial.settings')

# Create the ASGI application.
application = get_asgi_application()