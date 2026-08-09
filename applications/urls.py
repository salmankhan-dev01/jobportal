from django.urls import path

from . import views

urlpatterns = [
    path("apply/<int:id>/",views.apply_job,name="apply-job"),
    path("job/<int:job_id>/",views.job_applications,name="job-applications"),
    path("<int:id>/shortlist/",views.shortlist_candidate,name="shortlist-candidate"),
    path("<int:id>/rejected/",views.reject_candidate,name="rejected-candidate"),
    path("my/",views.my_applications,name="my-applications"),
    path("<int:id>/withdraw/",views.withdraw_application,name="withdraw-application"),
    path("",views.recruiter_applications,name="recruiter-applications")
]
