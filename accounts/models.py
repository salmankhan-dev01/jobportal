from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    CANDIDATE = "candidate"
    RECRUITER = "recruiter"
    ROLE_CHOICES = [
        (CANDIDATE, "Candidate"),
        (RECRUITER, "Recruiter"),
    ]
    role=models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=CANDIDATE
    )
    def __str__(self):
        return self.username

class CandidateProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="candidate_profile"
    )

    phone = models.CharField(max_length=15)

    skills = models.TextField()

    experience = models.PositiveIntegerField(default=0)

    education = models.CharField(max_length=255)

    resume = models.FileField(
        upload_to="resumes/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username
    
    
class CompanyProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="company_profile"
    )

    company_name = models.CharField(max_length=200)

    website = models.URLField(blank=True)

    location = models.CharField(max_length=200)

    description = models.TextField()

    logo = models.ImageField(
        upload_to="logos/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.company_name