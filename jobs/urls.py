from django.urls import path
from . import views

urlpatterns = [
    path("",views.job_list,name="job-list"),
    path("create/",views.create_job,name="create-job"),
    path("<int:id>/",views.job_detail,name="dob-details"),
    path("<int:id>/update/",views.update_job,name="update-job"),
    path("<int:id>/delete/",views.delete_job,name="delete-job"),
    path("my/",views.my_jobs,name="my"),
    path("<int:id>/close/",views.close_job,name="close-job"),
    path("<int:id>/open/",views.open_job,name="open-job")
]
