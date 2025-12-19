"""tutorial URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
"""

from django.contrib import admin
from django.urls import include, path
from rest_framework import routers

from tutorial.quickstart import views

# Create a router and register our viewsets with it.
router = routers.DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'groups', views.GroupViewSet)

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),
    # Wire up our API using automatic URL routing.
    path('', include(router.urls)),
    # Additionally, we include login URLs for the browsable API.
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]