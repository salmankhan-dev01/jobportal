from django.urls import path
from . import views

urlpatterns = [

    path("",views.home,name="home"),
    path("login/",views.login_page,name="login"),
    path("register/",views.register_page,name="register"),
    path("candidate/dashboard/",views.candidate_dashboard,name="candidate-dashboard"),
    path("recruiter/dashboard/",views.recruiter_dashboard,name="recruiter-dashboard"),
    path("candidate/applications/",views.my_applications,name="my-applications"),
    path("recruiter/jobs/create/",views.create_job_page,name="create-job"),
    path("recruiter/jobs/",views.my_jobs,name="my-jobs"),
    path("recruiter/jobs/<int:job_id>/applicants/",views.applicants,name="applicants")

]