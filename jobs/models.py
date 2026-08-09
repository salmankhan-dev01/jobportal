from django.db import models

# Create your models here.
from accounts.models import CompanyProfile



class Job(models.Model):

    FULL_TIME = "Full Time"
    PART_TIME = "Part Time"
    INTERNSHIP = "Internship"

    JOB_TYPE = [
        (FULL_TIME, "Full Time"),
        (PART_TIME, "Part Time"),
        (INTERNSHIP, "Internship"),
    ]

    company=models.ForeignKey(
        CompanyProfile,
        on_delete=models.CASCADE,
        related_name="jobs"
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=150)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE
    )

    experience = models.PositiveIntegerField()

    deadline = models.DateField()
    is_active=models.BooleanField(default=True)
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title