from .models import User
from rest_framework import serializers
from .models import CandidateProfile


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["username","email","password","role"]
        
        extra_kwargs={
            "password":{
                "write_only":True
            }
        }
    def create(self,validated_data):
        return User.objects.create_user(**validated_data)
    



class CandidateProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = CandidateProfile
        fields = "__all__"
        read_only_fields = ["user"]