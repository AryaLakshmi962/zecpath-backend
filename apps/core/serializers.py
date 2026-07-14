from rest_framework import serializers
from .models import User, Job, Application


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "name", "email", "role", "created_at"]


class JobSerializer(serializers.ModelSerializer):
    posted_by_name = serializers.CharField(source="posted_by.name", read_only=True)

    class Meta:
        model = Job
        fields = ["id", "title", "description", "posted_by", "posted_by_name", "created_at"]


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ["id", "user", "job", "status", "applied_at"]
