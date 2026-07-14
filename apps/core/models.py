from django.db import models


class User(models.Model):
    """
    Demo 'User' model representing a person on the Zecpath platform
    (kept separate from Django's built-in auth.User for this learning exercise).
    """
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=20,
        choices=[("candidate", "Candidate"), ("recruiter", "Recruiter"), ("admin", "Admin")],
        default="candidate",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.role})"


class Job(models.Model):
    """
    Represents a job posting created by a recruiter (a User with role='recruiter').
    """
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=1000)
    posted_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="jobs_posted"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Application(models.Model):
    """
    Represents a candidate's application to a specific job.
    Links User and Job together.
    """
    STATUS_CHOICES = [
        ("applied", "Applied"),
        ("shortlisted", "Shortlisted"),
        ("rejected", "Rejected"),
        ("selected", "Selected"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="applications")
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="applied")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "job")

    def __str__(self):
        return f"{self.user.name} -> {self.job.title} ({self.status})"
