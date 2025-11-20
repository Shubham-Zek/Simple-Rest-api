from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer

# Create your views here.
@api_view(['GET','POST'])
def studentApi(request):
    if request.method =="GET":
        students=Student.objects.all()
        serializer=StudentSerializer(students,many=True)
        return Response(serializer.data)
    elif request.method=='POST':
        serializer= StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Student is added successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET','PUT','PATCH','DELETE'])
def studentDetails(request,pk):
    # Get details
    try:
        student=Student.objects.get(id=pk)
    except Student.DoesNotExist:
        return Response({"Error":f'student with id:{pk} does not exist'},status=status.HTTP_404_NOT_FOUND)
    
    # GET
    if request.method=="GET":
        serializer=StudentSerializer(student)
        return Response(serializer.data)

    # PUT
    if request.method=="PUT":
        serializer=StudentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Data is updated successfully"})
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
    # PATCH
    if request.method=="PATCH":
        serializer=StudentSerializer(student,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Data is updated successfully"})
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    # DELETE
    if request.method=="DELETE":
        student.delete()
        return Response({"message":"Student data deleted successfully"})