from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Student
from .serializers import StudentSerializer
from django.shortcuts import  get_object_or_404


class StudentListCreateAPIView(APIView):
    
    def get(self,request):
        students=Student.objects.all()
        serializer=StudentSerializer(students,many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)    
    
class StudentDetailAPIView(APIView):
    # full update
    def put(self,request,pk):
        student = get_object_or_404(Student,pk=pk)
        
        serializer = StudentSerializer(
            student,
            data=request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
    def patch(self,request,pk):
        # partial update
            student = get_object_or_404(Student,pk=pk)
            serializer=StudentSerializer(
                student,
                data=request.data,
                partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
            
    def delete(self,request,pk):
                student = get_object_or_404(Student, pk=pk)
                student.delete()
                return Response(
                    {"message":"student deleted sucessfully"},
                    status=status.HTTP_200_OK
                )
               