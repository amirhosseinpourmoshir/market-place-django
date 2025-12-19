from rest_framework import serializers
from .models import *

class OTPSerializer(serializers.ModelSerializer):
    class Meta:
        model = OTP
        fields = ['id', 'user', 'otp', 'is_verified']
        read_only_fields = ['id', 'is_verified']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"