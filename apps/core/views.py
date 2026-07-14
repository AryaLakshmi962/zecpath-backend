from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Job, User
from .serializers import JobSerializer, UserSerializer


def home(request):
    """
    Home API endpoint (plain Django view, from Day 3).
    Returns a simple JSON response to confirm the backend is running.
    """
    return JsonResponse({"message": "Hello Zecpath Backend"})


class JobListAPIView(APIView):
    """
    GET /api/jobs/
    Returns a list of all job postings.
    """

    def get(self, request):
        jobs = Job.objects.all().order_by("-created_at")
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class JobCreateAPIView(APIView):
    """
    POST /api/jobs/create/
    Creates a new job posting.
    Expects: {"title": "...", "description": "...", "posted_by": <user_id>}
    """

    def post(self, request):
        serializer = JobSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserTestAPIView(APIView):
    """
    GET /api/users/test/
    Simple test endpoint that returns a fixed sample user payload,
    to verify DRF serialization and response handling independent of the database.
    """

    def get(self, request):
        sample_user = {
            "id": 0,
            "name": "Test Candidate",
            "email": "test.candidate@zecpath.com",
            "role": "candidate",
        }
        serializer = UserSerializer(sample_user)
        return Response(serializer.data, status=status.HTTP_200_OK)
