from django.urls import path
from . import views

urlpatterns = [
    path("jobs/", views.JobListAPIView.as_view(), name="ats-job-list"),
    path("jobs/<int:job_id>/apply/", views.JobApplyAPIView.as_view(), name="ats-job-apply"),
]
