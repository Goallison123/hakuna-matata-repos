from rest_framework import serializers

class LoginSerializer(serializers.Serializer):
    school_id = serializers.CharField()
    password = serializers.CharField()

class TokenSerializer(serializers.Serializer):
    access = serializers.CharField()
    refresh = serializers.CharField()
    school_id = serializers.CharField()
    role = serializers.CharField()


