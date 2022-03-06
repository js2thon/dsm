import json
from django.shortcuts import render
from rest_framework.generics import *
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions
from sdsm.serializers import *
from .models import  BaseSensitiveInfo,Metadata
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.pagination import *
from rest_framework.mixins import ListModelMixin,CreateModelMixin,UpdateModelMixin,DestroyModelMixin,RetrieveModelMixin
from rest_framework.pagination import *
# Create your views here.

# 自定义分页器
# class MyPageNumber(PageNumberPagination):
#     page_size = 100
#     page_size_query_param = 'size'
#     page_query_param = 'page'
#     max_page_size = None

class SensitiveDataViewSet(ModelViewSet):
    queryset = BaseSensitiveInfo.objects.all()
    serializer_class = SensitiveDataSerializer
    permission_classes = [permissions.IsAuthenticated]


# CBV: class base APIView
# class MetadataAPIView(APIView):
#     def get(self,request):
#         queryset = Metadata.objects.all().filter(classify='手机号')
#         serializer_class = MetadataSerializer(queryset,many=True)
#         pagination_class = MyPageNumber
#         return render(request,'metadata.html',{'metadataapi':serializer_class.data})


# CBV: GernericAPIView 5个实现
# class MetadataView(GenericAPIView,ListModelMixin,CreateModelMixin):
#     queryset = Metadata.objects.all()
#     serializer_class = MetadataSerializer
#     def get(self,request):
#         return self.list(request)
#     def post(self,request):
#         return self.create(request)
#
# class MetadataViewDetail(GenericAPIView,RetrieveModelMixin,DestroyModelMixin,UpdateModelMixin):
#     queryset = Metadata.objects
#     serializer_class = MetadataSerializer
#     def get(self,request,pk):
#         return self.retrieve(request,pk)
#     def put(self,request,pk):
#         return self.update(request,pk)
#     def delete(self,request,pk):
#         return self.delete(request,pk)
#


class MetadataView(ListCreateAPIView):
    # 数据脱敏函数
    def data_mask(data):
        for i in data:
            if i['classify'] == '手机号':
                # phone = str(i['simpling01'])
                phone = i['simpling01']
                phone = phone.replace(phone[3:7], '****')
                i['simpling01'] = phone
        return data

    def get(self,request):
        queryset = Metadata.objects.all()[:100] # .filter(classify='手机号')
        serializer_class = MetadataSerializer(queryset,many=True)
        pagination_class = PageNumberPagination
        data = serializer_class.data
        for i in data:
            data = MetadataView.data_mask(data)
        return render(request,'metadata.html',{'metadataapi':data})


class MetadataViewDetail(RetrieveUpdateDestroyAPIView):
    queryset = Metadata.objects.all()
    serializer_class = MetadataSerializer
    pagination_class = PageNumberPagination