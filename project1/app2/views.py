from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.viewsets import ViewSet,ModelViewSet
from app1.serializers import StudentModelSerializer
from app1.models import Student
from rest_framework.response import Response
# Create your views here.

class StudentViewSetView(ViewSet):
    def list(self,request,*args,**kwargs):
        students=Student.objects.all()
        serializer=StudentModelSerializer(students,many=True)
        return Response(data=serializer.data)

    def retrieve(self,request,*args,**kwargs):
        student=Student.objects.get(id=kwargs.get('pk'))
        serializer=StudentModelSerializer(student)
        return Response(data=serializer.data)

    def create(self,request,*args,**kwargs):
        serializer=StudentModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)
        else:
            return Response(data=serializer.errors)

    def update(self,request,*args,**kwargs):
        student=Student.objects.get(id=kwargs.get('pk'))
        serializer=StudentModelSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)

    def destroy(self,request,*args,**kwargs):
        Student.objects.get(id=kwargs.get('pk')).delete()
        return Response({'msg':'Data Deleted'})
    

class StudentModelViewSet(ModelViewSet):
    serializer_class=StudentModelSerializer
    queryset=Student.objects.all()