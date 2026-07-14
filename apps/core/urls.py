from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("jobs/", views.JobListAPIView.as_view(), name="job-list"),
    path("jobs/create/", views.JobCreateAPIView.as_view(), name="job-create"),
    path("users/test/", views.UserTestAPIView.as_view(), name="user-test"),
]
