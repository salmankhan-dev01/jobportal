from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from datetime import date

from accounts.permissions import IsCandidate,IsRecruiter
from accounts.models import CandidateProfile,CompanyProfile

from jobs.models import Job

from .models import Application
from .serializers import ApplicationSerializer

@api_view(["POST"])
@permission_classes([IsAuthenticated,IsCandidate])
def apply_job(request,id):
    try:
        candidate=CandidateProfile.objects.get(user=request.user)
    except CandidateProfile.DoesNotExist:
        return Response({"message":"Create Candidate profile first"},status=status.HTTP_400_BAD_REQUEST)
    try:
        job =Job.objects.get(id=id)
    except Job.DoesNotExist:
        return Response({"message":"Job not found"},status=status.HTTP_404_NOT_FOUND)
    if not job.is_active:
        return Response({"message":"The Job is closed."},status=status.HTTP_400_BAD_REQUEST)
    if job.deadline < date.today():

        return Response({"message": "Application deadline has passed."},status=status.HTTP_400_BAD_REQUEST)
    if Application.objects.filter(candidate=candidate,job=job).exists():
        return Response(
            {"message":"Already Applies"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    serializer=ApplicationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(
            candidate=candidate,
            job=job
        )
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        

@api_view(["GET"])
@permission_classes([IsAuthenticated,IsRecruiter])
def job_applications(request,job_id):
    try:
        company=CompanyProfile.objects.get(user=request.user)
    except CompanyProfile.DoesNotExist:
        return Response({"message":"Create Company profile first"},status=status.HTTP_400_BAD_REQUEST)
    try:
        job=Job.objects.get(id=job_id)
    except Job.DoesNotExist:
        return Response({
            "message":"Job not found"
        },status=status.HTTP_404_NOT_FOUND)
    if job.company!=company:
        return Response({"message":"Permission Denied"},status=status.HTTP_403_FORBIDDEN)
    application=Application.objects.filter(job=job)
    serializer=ApplicationSerializer(application,many=True)
    return Response(serializer.data)


@api_view(["PUT"])
@permission_classes([IsAuthenticated, IsRecruiter])
def shortlist_candidate(request, id):

    try:
        application = Application.objects.get(id=id)

    except Application.DoesNotExist:

        return Response(
            {
                "message":"Application not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )

    if application.job.company.user != request.user:

        return Response(
            {
                "message":"Permission denied"
            },
            status=status.HTTP_403_FORBIDDEN
        )

    application.status = Application.SHORTLISTED

    application.save()

    return Response(
        {
            "message":"Candidate shortlisted"
        }
    )


@api_view(["PUT"])
@permission_classes([IsAuthenticated, IsRecruiter])
def reject_candidate(request, id):

    try:
        application = Application.objects.get(id=id)

    except Application.DoesNotExist:

        return Response(
            {
                "message":"Application not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )

    if application.job.company.user != request.user:

        return Response(
            {
                "message":"Permission denied"
            },
            status=status.HTTP_403_FORBIDDEN
        )

    application.status = Application.REJECTED

    application.save()

    return Response(
        {
            "message":"Candidate rejected"
        }
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated,IsCandidate])
def my_applications(request):
    try:
        candidate=CandidateProfile.objects.get(user=request.user)
    except CandidateProfile.DoesNotExist:
        return Response({"message":"Create candidate profile first"},status=status.HTTP_400_BAD_REQUEST)
    application=Application.objects.filter(candidate=candidate).order_by("-applied_at")
    serializer=ApplicationSerializer(application,many=True)
    return Response(serializer.data)


@api_view(["DELETE"])
@permission_classes([IsAuthenticated, IsCandidate])
def withdraw_application(request, id):

    try:
        application = Application.objects.get(id=id)

    except Application.DoesNotExist:

        return Response(
            {
                "message": "Application not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )

    if application.candidate.user != request.user:

        return Response(
            {
                "message": "Permission denied"
            },
            status=status.HTTP_403_FORBIDDEN
        )
    if application.status==Application.SHORTLISTED:
        return Response({
            "message":"Shortlist candidates cannot be withdrawn"
        },status=status.HTTP_400_BAD_REQUEST)
    application.delete()

    return Response(
        {
            "message": "Application withdrawn successfully"
        },
        status=status.HTTP_200_OK
    )
    
@api_view(["GET"])
@permission_classes([IsAuthenticated, IsRecruiter])
def recruiter_applications(request):

    applications = Application.objects.filter(
        job__company__user=request.user
    ).order_by("-applied_at")

    serializer = ApplicationSerializer(
        applications,
        many=True
    )

    return Response(serializer.data)