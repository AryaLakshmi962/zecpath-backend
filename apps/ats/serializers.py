from rest_framework import serializers

from .models import Employer, Candidate, Job, Application


class EmployerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employer
        fields = ["id", "company_name", "industry", "website", "created_at"]


class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = ["id", "full_name", "phone", "experience_years", "created_at"]


class JobSerializer(serializers.ModelSerializer):
    employer_name = serializers.CharField(source="employer.company_name", read_only=True)

    class Meta:
        model = Job
        fields = [
            "id", "title", "description", "location",
            "salary_min", "salary_max", "is_active",
            "employer", "employer_name", "created_at",
        ]


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ["id", "job", "candidate", "status", "applied_at"]
        read_only_fields = ["status", "applied_at"]
