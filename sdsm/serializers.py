from rest_framework import serializers
from .models import BaseSensitiveInfo,Metadata

class SensitiveDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = BaseSensitiveInfo
        fields = '__all__'


class MetadataSerializer(serializers.ModelSerializer):
    class Meta:
        model = Metadata
        fields = '__all__'