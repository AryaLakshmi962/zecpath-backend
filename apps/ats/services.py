"""
Business logic for the ats app, kept out of views.py on purpose.

Separation of concerns:
- views.py only translates HTTP <-> Python (parse request, call a service,
  shape a response).
- services.py contains the actual business rules, so they can be tested and
  reused (e.g. from a management command, a Celery task, or another view)
  without going through the HTTP layer at all.
"""

from django.core.exceptions import ValidationError

from .models import Application, Job


def submit_application(job: Job, candidate) -> Application:
    """
    Create an Application for a candidate against a job, enforcing the
    business rule that a candidate cannot apply to the same job twice
    and cannot apply to an inactive job posting.
    """
    if not job.is_active:
        raise ValidationError("This job is no longer accepting applications.")

    if Application.objects.filter(job=job, candidate=candidate).exists():
        raise ValidationError("You have already applied to this job.")

    return Application.objects.create(job=job, candidate=candidate)


def close_job(job: Job) -> Job:
    """Mark a job as inactive so it stops accepting new applications."""
    job.is_active = False
    job.save(update_fields=["is_active"])
    return job


def shortlist_application(application: Application) -> Application:
    """Move an application to the 'shortlisted' status."""
    application.status = "shortlisted"
    application.save(update_fields=["status"])
    return application
