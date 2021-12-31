from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from sdsm.serializers import SensitiveDataSerializer
from .models import  BaseSensitiveInfo

# Create your views here.

class SensitiveDataViewSet(ModelViewSet):
    queryset = BaseSensitiveInfo.objects.all()[:5]
    serializer_class = SensitiveDataSerializer






