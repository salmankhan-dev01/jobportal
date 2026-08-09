from rest_framework import serializers
from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(
        source="job.title",
        read_only=True
    )
    company = serializers.CharField(
        source="job.company.company_name",
        read_only=True
    )
    location = serializers.CharField(
        source="job.location",
        read_only=True
    )
    candidate_name = serializers.CharField(
        source="candidate.user.username",
        read_only=True
    )
    class Meta:
        model = Application

        fields = [
            "id",
            "job",
            "job_title",
            "company",
            "location",
            "status",
            "candidate_name",
            "applied_at",
        ]
        read_only_fields=[
            "candidate",
            "status",
            "applied_at"
        ]