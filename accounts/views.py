from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import RegisterSerializer

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from .models import CandidateProfile,CompanyProfile
from .serializers import CandidateProfileSerializer
from .permissions import IsCandidate,IsRecruiter
from .company_serializers import CompanyProfileSerializer



@api_view(["GET"])
def home(request):
    return Response({"message":"Wellcome to job portal"})


@api_view(["POST"])
def register(request):
    serializer=RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"User Register Successful"},status=status.HTTP_201_CREATED)
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
    
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def profile(request):

    return Response({
        "id": request.user.id,
        "username": request.user.username,
        "email": request.user.email,
    })


@api_view(["POST"])
@permission_classes([IsAuthenticated,IsCandidate])
def create_candidate_profile(request):
    
    if CandidateProfile.objects.filter(user=request.user).exists():
        return Response(
            {"message":"Profile already exist."},
            status=status.HTTP_400_BAD_REQUEST
        )
    serializer = CandidateProfileSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save(user=request.user)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated,IsCandidate])
def candidate_profile(request):
    try:
        profile = CandidateProfile.objects.get(user=request.user)
    except CandidateProfile.DoesNotExist:
        return Response(
            {"message":"Profile Not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    serializer = CandidateProfileSerializer(profile)

    return Response(serializer.data)


@api_view(["PUT"])
@permission_classes([IsAuthenticated,IsCandidate])
def update_candidate_profile(request):

    try:
        profile = CandidateProfile.objects.get(user=request.user)
    except CandidateProfile.DoesNotExist:
        return Response(
            {"message":"Profile Not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    serializer = CandidateProfileSerializer(
        profile,
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(serializer.data)

    return Response(serializer.errors)


#-----------------------------------------------------------------------------------------


@api_view(["POST"])
@permission_classes([IsAuthenticated, IsRecruiter])
def create_company_profile(request):

    if CompanyProfile.objects.filter(user=request.user).exists():
        return Response(
            {"message": "Company profile already exists"},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = CompanyProfileSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(user=request.user)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(["PUT"])
@permission_classes([IsAuthenticated, IsRecruiter])
def update_company_profile(request):

    try:
        profile = CompanyProfile.objects.get(user=request.user)

    except CompanyProfile.DoesNotExist:
        return Response(
            {"message": "Company profile not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = CompanyProfileSerializer(
        profile,
        data=request.data
    )

    if serializer.is_valid():
        serializer.save()

        return Response(serializer.data)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
    
@api_view(["GET"])
@permission_classes([IsAuthenticated, IsRecruiter])
def company_profile(request):

    try:
        profile = CompanyProfile.objects.get(user=request.user)

    except CompanyProfile.DoesNotExist:
        return Response(
            {"message": "Company profile not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = CompanyProfileSerializer(profile)

    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def current_user(request):

    user = request.user

    return Response({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role
    })