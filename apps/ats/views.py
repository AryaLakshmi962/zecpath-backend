from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework import status

from apps.core.utils import api_response
from .models import Job, Candidate
from .serializers import JobSerializer
from . import services


class JobListAPIView(APIView):
    """GET /api/ats/jobs/ -- list all active job postings."""

    def get(self, request):
        jobs = Job.objects.filter(is_active=True).select_related("employer")
        serializer = JobSerializer(jobs, many=True)
        return api_response(data=serializer.data, message="Jobs retrieved successfully.")


class JobApplyAPIView(APIView):
    """
    POST /api/ats/jobs/<job_id>/apply/
    Body: {"candidate_id": <id>}

    The view stays thin: it fetches objects and delegates the actual
    business rule (duplicate check, active-job check) to services.py.
    """

    def post(self, request, job_id):
        job = get_object_or_404(Job, pk=job_id)
        candidate_id = request.data.get("candidate_id")
        candidate = get_object_or_404(Candidate, pk=candidate_id)

        try:
            application = services.submit_application(job=job, candidate=candidate)
        except ValidationError as exc:
            return api_response(
                message=str(exc.message if hasattr(exc, "message") else exc),
                success=False,
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        return api_response(
            data={"application_id": application.id, "status": application.status},
            message="Application submitted successfully.",
            status_code=status.HTTP_201_CREATED,
        )
