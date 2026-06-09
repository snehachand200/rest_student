from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from app1.models import Student
from app1.serializers import StudentSerializer,StudentModelSerializer
from rest_framework import status
# Create your views here.

class Home(APIView):
    def get(self,request):
        s='hello world'
        return Response({'msg':s})
    
    def post(self,request):
        n1=request.data.get("num1")
        n2=request.data.get("num2")
        s=int(n1)+int(n2)
        return Response({'Sum':s})

class StudentsView(APIView):
    def get(self,request):
        students=Student.objects.all()
        res=StudentSerializer(students,many=True)
        return Response(data=res.data)
    
    def post(self,request):
        name=request.data.get('name')
        place=request.data.get('place')
        email=request.data.get('email')
        Student.objects.create(name=name,place=place,email=email)
        return Response({'msg':"Student data added"})
    
class StudentDetailView(APIView):
    def get(self,request,*args,**kwargs):
        try:
            student=Student.objects.get(id=kwargs.get('id'))
            serializer=StudentSerializer(student)
            return Response(data=serializer.data)
        except:
            return Response({'msg':'matching query does not exist'},status=status.HTTP_404_NOT_FOUND)

    def delete(self,request,*args,**kwargs):
        try:
            Student.objects.get(id=kwargs.get('id')).delete()
            return Response({'msg':'data deleted'})
        except:
            return Response({'msg':'matching query does not exist'},status=status.HTTP_404_NOT_FOUND)
    
    def put(self,request,*args,**kwargs):
        student=Student.objects.get(id=kwargs.get('id'))
        name=request.data.get('name')
        place=request.data.get('place')
        email=request.data.get('email')
        student.name=name
        student.place=place
        student.email=email
        student.save()
        return Response({'msg':'data updated'})
    
class StudentValidateView(APIView):
    def post(self,request):
        # try:
            serializer=StudentSerializer(data=request.data)
            if serializer.is_valid():
                Student.objects.create(**serializer.validated_data)
                return Response(data=serializer.data)
            else:
                return Response(data=serializer.errors)
        # except ValueError:
        #     return Response({'msg':"name is too short"},status=status.HTTP_404_NOT_FOUND)

class StudentUpdateview(APIView):
    def put(self,request,*args,**kwargs):
        student=Student.objects.get(id=kwargs.get('id'))
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            student.name=serializer.validated_data.get('name')
            student.place=serializer.validated_data.get('place')
            student.email=serializer.validated_data.get('email')
            student.save()
            return Response(data=serializer.data)
        else:
            return Response(data=serializer.errors)
        
class StudentModelView(APIView):
    def post(self,request,*args,**kwargs):
        serializer=StudentModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)
        else:
            return Response(data=serializer.errors)
        
class StudentModelUpdateView(APIView):
    def put(self,request,*args,**kwargs):
        student=Student.objects.get(id=kwargs.get('id'))
        serializer=StudentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)