from django.shortcuts import render

# Create your views here.
from django.shortcuts import render


def home(request):

    return render(
        request,
        "index.html"
    )


def login_page(request):

    return render(
        request,
        "auth/login.html"
    )


def register_page(request):

    return render(
        request,
        "auth/register.html"
    )
    
def candidate_dashboard(request):
    return render(
        request,
        "candidate/dashboard.html"
    )


def recruiter_dashboard(request):
    return render(
        request,
        "recruiter/dashboard.html"
    )
    
def my_applications(request):
    return render(request,"candidate/my_applications.html")

def create_job_page(request):
    return render(request,"recruiter/create_job.html")

def my_jobs(request):
    return render(request,"recruiter/my_jobs.html")

def applicants(request,job_id):
    return render(request,"recruiter/applicants.html",{"job_id":job_id})