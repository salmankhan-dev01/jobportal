from rest_framework import serializers

from .models import Job

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model=Job
        fields="__all__"
        read_only_fields=[
            "company",
            "created_at"
        ]
        
#------------------------------------------------------------------------
# api/register //
# api/login //
# api/candidate/create
# api/candidate
# api/candidate/update
# api/company
# api/company/create
# api/company/update
# api/jobs
# api/jobs/create
# api/jobs/id/update
# api/jobs/id/delete
# api/applications/apply/jobid/
# api/jobs/my-jobs it fetch all job of each recricuter
# api/applications/job/job_id 
# api/applications/id/shortlist
# api/applicatins/id/rejected


#------------------------------------------------------------------------------------------
