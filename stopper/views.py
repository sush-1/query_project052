from django.shortcuts import render
from rest_framework.views import APIView
from stopper.serializers import StudentRegisterSerializer,SalesmanSerializer,CustomerSerializer,CustomerGetSerializer,OrderCreateSerializer,GetAllOrderSerializer
from rest_framework.response import Response
from rest_framework import status
from stopper.models import Customer,Salesman,Order

# Create your views here.
class StudentRegisterView(APIView):
    def post(self,request,*args,**kwargs):
        serializer=StudentRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"student created successfully "},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class SalesCreateAPiView(APIView):
    def post(self,request,*args,**kwargs):
        serializer=SalesmanSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"messgae":"salesman created successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

class CustomerCreateApiView(APIView):
    def post(self,request,*args,**Kwargs):
        serializer=CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"messgae":"Customer created successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def get(self,request,*args,**kwargs):
        data=Customer.objects.all()
        serializer=CustomerGetSerializer(instance=data,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

class OrderCreateApiView(APIView):
    def post(self,request,*args,**kwargs):
        serializer=OrderCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"messgae":"Order created successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def get(self,request,*args,**kwargs):
        data=Order.objects.all()
        serializer=GetAllOrderSerializer(instance=data,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
        
