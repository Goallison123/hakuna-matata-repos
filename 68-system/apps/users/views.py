from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .services import login_by_school_id
from .selectors import get_all_users 
from .serializers import LoginSerializer

class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        user = LoginSerializer(data=request.data)
        user.is_valid(raise_exception=True)
        tokens = login_by_school_id(
            school_id=user.validated_data['school_id'],
            password=user.validated_data['password']
        )
        return Response(tokens)

class MeView(APIView):
    def get(self, request):
        return Response({
            "school_id": request.user.school_id, 
            "role": request.user.role
        })

    
class GetUsersView(APIView):
    def get(self, request):
        users = get_all_users
        return Response (users)
