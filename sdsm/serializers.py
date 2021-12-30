from rest_framework import serializers
from .models import BaseSensitiveInfo

class SensitiveDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = BaseSensitiveInfo
        fields = '__all__'
