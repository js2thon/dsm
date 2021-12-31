from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions
from sdsm.serializers import SensitiveDataSerializer
from .models import  BaseSensitiveInfo

# Create your views here.

class SensitiveDataViewSet(ModelViewSet):
    queryset = BaseSensitiveInfo.objects.all()
    serializer_class = SensitiveDataSerializer
    permission_classes = [permissions.IsAuthenticated]






