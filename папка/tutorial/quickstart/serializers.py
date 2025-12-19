"""
Serializers for the quickstart app.

These serializers use hyperlinked representations for the built-in User and Group
models. This corresponds to step 2 of the Django REST framework quickstart.
"""
from django.contrib.auth.models import Group, User
from rest_framework import serializers


class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'username', 'email', 'groups']


class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ['url', 'name']