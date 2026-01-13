from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

# Create your models here.
postal_validator=RegexValidator(regex=r"^\d{6}$",message="Postal code must be enter 6 digits only ")

phone_validator=RegexValidator(regex=r"^\+?1?\d{9,15}$",message="phone number must be enter 10 digits only ")

#username,first_name,last_name,email,passwoard
class StudentRegister(AbstractUser):
    city=models.CharField(max_length=200)
    address=models.TextField(max_length=500)
    postal_code=models.CharField(validators=[postal_validator])
    phone_no=models.CharField(validators=[phone_validator],max_length=15)

    def save(self,*args,**kwargs):
        self.full_clean()
        super().save(*args,**kwargs)

    def __str__(self):
        return self.username








class Salesman(models.Model):
    salesman_id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=200)
    city=models.CharField(max_length=200,null=True,blank=True)
    commission=models.DecimalField(max_digits=4,decimal_places=2)

    def __str__(self):
        return f"{self.name} {self.city} "
    


class Customer(models.Model):
    customer_id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=200)
    city=models.CharField(max_length=200)
    grade=models.IntegerField(null=True,blank=True)
    salesman=models.ForeignKey('Salesman',on_delete=models.SET_NULL,null=True,related_name='customers')

    def __str__(self):
        return f"{self.name} {self.city}"
    

class Order(models.Model):
    order_no=models.IntegerField(primary_key=True)
    purch_amnt=models.DecimalField(max_digits=10,decimal_places=2)
    order_date=models.DateField()
    customer=models.ForeignKey('Customer',on_delete=models.CASCADE,related_name='orders')
    salesman=models.ForeignKey('Salesman',on_delete=models.SET_NULL,null=True,related_name='orders')

    def __str__(self):
        return f"{self.order_no}  {self.customer.name}"

    
    
    