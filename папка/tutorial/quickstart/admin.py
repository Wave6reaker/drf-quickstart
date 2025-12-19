"""
Admin module for the quickstart app.

This file registers the built-in User and Group models so they appear in the
Django admin interface. To keep the example simple, we unregister any default
registrations and re-register them explicitly.
"""
from django.contrib import admin
from django.contrib.auth.models import Group, User

# Unregister default registrations to avoid duplication if they were already
# registered by Django's auth app.
try:
    admin.site.unregister(Group)
except admin.sites.NotRegistered:
    pass

try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

# Register the User and Group models.
admin.site.register(User)
admin.site.register(Group)