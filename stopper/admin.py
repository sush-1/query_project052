from django.contrib import admin
from stopper.models import Salesman,Customer,Order,StudentRegister

# Register your models here.
admin.site.register(Salesman)
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(StudentRegister)