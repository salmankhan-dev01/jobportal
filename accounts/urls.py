from django.urls import path
from . import views
urlpatterns = [
    path("",views.home),
    path("register/",views.register),
    path("profile/",views.profile),
    path(
        "candidate/create/",
        views.create_candidate_profile,
        name="candidate-create"
    ),

    path(
        "candidate/",
        views.candidate_profile,
        name="candidate-profile"
    ),

    path(
        "candidate/update/",
        views.update_candidate_profile,
        name="candidate-update"
    ),
    path(
    "company/create/",
    views.create_company_profile,
    name="company-create"
    ),

    path(
        "company/",
        views.company_profile,
        name="company-profile"
    ),

    path(
        "company/update/",
        views.update_company_profile,
        name="company-update"
    ),
    path("me/",views.current_user,name="current-user"),
]
