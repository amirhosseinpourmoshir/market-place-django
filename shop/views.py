from django.shortcuts import render
from rest_framework import generics
from .serializers import OTPSerializer
# Create your views here.

# login views 
class OTPView(generics.CreateAPIView):
    serializer_class = OTPSerializer

