from django.shortcuts import render
from rest_framework.views import APIView
from crudApiApp.serializers import StudentSerializers
from crudApiApp.models import *
from rest_framework.response import Response
# Create your views here.

#get,post,put,patch,delete
class StudentCreateListApi(APIView):
    def get(self,request):
        student_data=StudentModel.objects.all()
        serializer=StudentSerializers(student_data,many=True)
        return Response({
            "success":True,
            "message":"Data reterived Successfully",
            "data":serializer.data
        })
    
    def post(self,request):
        serializer=StudentSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
            "success":True,
            "message":"Data create Successfully",
            "data":serializer.data               
            })
        return Response({
            "success":False,
            "error":serializer.data
        })    


class StudentDetailAPI(APIView):
    def get_data(self,pk):
        try:
            student=StudentModel.objects.get(id=pk)
            return student
        except:
            return Response({
                "success":False,
                "message":"Data get Successfully",
            })            
    def get(self,request,pk):
        student=self.get_data(pk)
        serializer=StudentSerializers(student)
        return Response({
            "success":True,
            "message":"Data create Successfully",
            "data":serializer.data   
        })    
    
    def put(self,request,pk):    
        student=self.get_data(pk)
        serializer=StudentSerializers(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success":True,
                "message":"Data Update Successfully",
                "data":serializer.data  
            })
    def patch(self,request,pk):        
         student=self.get_data(pk)
         serializer=StudentSerializers(student,data=request.data,partial=True)
         if serializer.is_valid():
             serializer.save()
             return Response({
                 "success":True,
                 "message":"Data Update Successfully",
                 "data":serializer.data  
                    })
    def delete(self,request,pk):        
        self.get_data(pk).delete()        
        return Response({
                 "success":True,
                 "message":"Data"
                    })     