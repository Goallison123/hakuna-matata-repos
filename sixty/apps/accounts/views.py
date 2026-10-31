from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import LoginSerializer, UserSerializer, RegisterSerializer
from .services import login_user, logout_user, register_user

class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = register_user(
            registration_no=serializer.validated_data['registration_no'],
            username=serializer.validated_data['username'],
            password = serializer.validated_data['password']
        )

        user_data = UserSerializer(result['user']).data

        return Response({
            "message": "User registered successfully.",
            "user": user_data,
            "access": result['access'],
            "refresh": result['refresh']
        },
        status=status.HTTP_201_CREATED
        )
        


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            result = login_user(
                registration_no=serializer.validated_data['registration_no'],
                password = serializer.validated_data['password']
            )
        except ValueError as e:
            return Response ({
                "error": str(e)
            }, 
            status=status.HTTP_401_UNAUTHORIZED
            )

        user_data = UserSerializer(result['user']).data

        return Response({
            "message": "Login success",
            "user": user_data,
            "access": result['access'],
            "refresh": result['refresh']
        },
        status=status.HTTP_200_OK
        )


class LogoutView(APIView):
    def post(self, request):
        try:
            refresh = request.data.get('refresh')
            remove_token = logout_user(refresh)
            return Response({
                "message": "Logged out"
            })
        except:
            return Response({
                "error": "Invalid token"
            },
            status=status.HTTP_400_BAD_REQUEST
            )
            