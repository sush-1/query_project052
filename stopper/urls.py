from django.urls import path
from stopper.views import StudentRegisterView,SalesCreateAPiView,CustomerCreateApiView,OrderCreateApiView

urlpatterns = [
    path('student/register/',StudentRegisterView.as_view(),name="register"),
    path('salesman/create/',SalesCreateAPiView.as_view(),name="salesman_create"),
    path('customer/create/',CustomerCreateApiView.as_view(),name="customer_create"),
    path('allcustomer/',CustomerCreateApiView.as_view(),name="customer_all"),
    path('order/create/',OrderCreateApiView.as_view(),name="oredr_create"),
    path('allorders/',OrderCreateApiView.as_view(),name="oredrs_all")
]