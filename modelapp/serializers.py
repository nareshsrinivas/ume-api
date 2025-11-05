from rest_framework import serializers
from .models import SampleModel

class SampleModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = SampleModel
        fields = ['id', 'username', 'email', 'mobile_number']
        read_only_fields = ['id']
