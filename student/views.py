from django.shortcuts import render

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.response import Response

from .serializers import StudentSerializer

from . models import Student
# Create your views here.


class StudentListCreateView(ListCreateAPIView):

    # def get(self,request,*args,**kwargs):

        queryset = Student.objects.all()

        serializer_class = StudentSerializer

        


class StudentRetreiveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

        lookup_field = 'id'

        queryset = Student.objects.all()

        serializer_class = StudentSerializer


