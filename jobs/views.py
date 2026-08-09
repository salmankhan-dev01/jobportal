from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from accounts.permissions import IsRecruiter
from accounts.models import CompanyProfile

from .models import Job
from .serializers import JobSerializer


@api_view(["POST"])
@permission_classes([IsAuthenticated,IsRecruiter])
def create_job(request):
    try:
        company=CompanyProfile.objects.get(user=request.user)
    except CompanyProfile.DoesNotExist:
        return Response(
            {
                "message":"Create Company Profile First"
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    serializer=JobSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(company=company)
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(["GET"])
def job_list(request):
    jobs=Job.objects.all()
    search=request.query_params.get("search")
    location = request.query_params.get("location")
    job_type = request.query_params.get("job_type")
    experience = request.query_params.get("experience")
    if location:
        jobs = jobs.filter(
            location__icontains=location
        )

    if job_type:
        jobs = jobs.filter(
            job_type=job_type
        )

    if experience:
        jobs = jobs.filter(
            experience=experience
        )
    if search :
        jobs=jobs.filter(title__icontains=search)
    serializer=JobSerializer(jobs,many=True)
    return Response(serializer.data)
    

@api_view(["GET"])
def job_detail(request, id):

    try:
        job = Job.objects.get(id=id)

    except Job.DoesNotExist:

        return Response(
            {"message": "Job not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = JobSerializer(job)

    return Response(serializer.data)

@api_view(["PUT"])
@permission_classes([IsAuthenticated,IsRecruiter])
def update_job(request,id):
    try:
        job=Job.objects.get(id=id)
    except Job.DoesNotExist:
        return Response(
            {"message":"Job not found"},
            status=status.HTTP_404_NOT_FOUND
            
        )
    if job.company.user != request.user:
        return Response(
            {"message":"Permission Denied"},
            status=status.HTTP_403_FORBIDDEN
        )
    serializer=JobSerializer(job,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(["DELETE"])
@permission_classes([IsAuthenticated, IsRecruiter])
def delete_job(request, id):

    try:
        job = Job.objects.get(id=id)

    except Job.DoesNotExist:

        return Response(
            {"message": "Job not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if job.company.user != request.user:

        return Response(
            {"message": "Permission denied"},
            status=status.HTTP_403_FORBIDDEN
        )

    job.delete()

    return Response(
        {"message": "Job deleted successfully"},
        status=status.HTTP_200_OK
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated,IsRecruiter])
def my_jobs(request):
    try:
        company=CompanyProfile.objects.get(user=request.user)
    except CompanyProfile.DoesNotExist:
        return Response(
            {"messsage":"Create company profile first"},
            status=status.HTTP_400_BAD_REQUEST
        )
    jobs=Job.objects.filter(company=company).order_by("-created_at")
    serializer=JobSerializer(jobs,many=True)
    return Response(serializer.data)

@api_view(["PUT"])
@permission_classes([IsAuthenticated, IsRecruiter])
def close_job(request, id):

    try:
        job = Job.objects.get(id=id)

    except Job.DoesNotExist:

        return Response(
            {"message": "Job not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if job.company.user != request.user:

        return Response(
            {"message": "Permission denied"},
            status=status.HTTP_403_FORBIDDEN
        )

    job.is_active = False
    job.save()

    return Response(
        {"message": "Job closed successfully"}
    )
    
@api_view(["PUT"])
@permission_classes([IsAuthenticated, IsRecruiter])
def open_job(request, id):

    try:
        job = Job.objects.get(id=id)

    except Job.DoesNotExist:

        return Response(
            {"message": "Job not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if job.company.user != request.user:

        return Response(
            {"message": "Permission denied"},
            status=status.HTTP_403_FORBIDDEN
        )

    job.is_active = True
    job.save()

    return Response(
        {"message": "Job opened successfully"}
    )



