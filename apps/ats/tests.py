from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Employer, Candidate, Job, Application
from . import services


class SubmitApplicationServiceTests(TestCase):
    """
    Tests for the business rules in services.py, exercised directly —
    independent of any view or HTTP layer, which is the whole point of
    keeping business logic in a service module.
    """

    def setUp(self):
        employer_user = User.objects.create(username="employer1")
        candidate_user = User.objects.create(username="candidate1")
        self.employer = Employer.objects.create(user=employer_user, company_name="Zecpath Technologies")
        self.candidate = Candidate.objects.create(user=candidate_user, full_name="Test Candidate")
        self.job = Job.objects.create(
            employer=self.employer, title="Backend Developer", description="Django role"
        )

    def test_submit_application_succeeds_for_active_job(self):
        application = services.submit_application(job=self.job, candidate=self.candidate)
        self.assertEqual(application.job, self.job)
        self.assertEqual(application.candidate, self.candidate)
        self.assertEqual(application.status, "applied")

    def test_submit_application_rejects_duplicate(self):
        services.submit_application(job=self.job, candidate=self.candidate)
        with self.assertRaises(ValidationError):
            services.submit_application(job=self.job, candidate=self.candidate)

    def test_submit_application_rejects_inactive_job(self):
        services.close_job(self.job)
        with self.assertRaises(ValidationError):
            services.submit_application(job=self.job, candidate=self.candidate)

    def test_shortlist_application_updates_status(self):
        application = services.submit_application(job=self.job, candidate=self.candidate)
        updated = services.shortlist_application(application)
        self.assertEqual(updated.status, "shortlisted")
        self.assertEqual(Application.objects.get(pk=application.pk).status, "shortlisted")
