from rest_framework import serializers
from .models import User

class LoginSerializer(serializers.Serializer):
    registration_no = serializers.CharField()
    password = serializers.CharField(write_only=True)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['user_id', 'registration_no', 'username']
        read_only_fields = ['user_id']


class RegisterSerializer(serializers.Serializer):
    registration_no = serializers.CharField(max_length=15)
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, min_length=8)

    def validate_registration_no(self, value):
        if User.objects.filter(registration_no=value).exists():
            raise serializers.ValidationError("Registration ID already registered.")
        return value

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already used.")
        return value
