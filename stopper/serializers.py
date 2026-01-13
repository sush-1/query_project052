from rest_framework import serializers
from stopper.models import StudentRegister,Salesman,Customer,Order


class StudentRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model=StudentRegister
        fields=['username','first_name','last_name','email','password','city','address','postal_code','phone_no']
        extra_kwargs={"password":{"write_only":True}}

    
    def create(self,validated_data):
        password=validated_data.pop('password')
        user=StudentRegister(**validated_data)
        user.set_password(password)
        user.save()
        return user
    
class SalesmanSerializer(serializers.ModelSerializer):
    class Meta:
        model=Salesman
        fields=['salesman_id','name','city','commission']

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model=Customer
        fields=['customer_id',"name","city","grade","salesman"]


class CustomerGetSerializer(serializers.ModelSerializer):
    salesman=SalesmanSerializer(read_only=True)
    class Meta:
        model=Customer
        fields=['customer_id',"name","city","grade","salesman"]

class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model=Order
        fields=['order_no','purch_amnt','order_date','customer','salesman']

class GetAllOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model=Order
        fields=['order_no','purch_amnt','order_date','customer','salesman']
        
