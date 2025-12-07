from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
User = get_user_model()

class GetAllUsers(APIView):
    def get(self,request):
        qs = User.objects.all()
        serializers =UserSerializer(qs,many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)

class RegisterView(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)    

        if not serializer.is_valid():
            return Response({
                'error':serializer.errors,
                'message':'Invalid Data'
            }, status=status.HTTP_401_UNAUTHORIZED)
        serializer.save()
        user = User.objects.get(email=serializer.data['email'])
        refresh = RefreshToken.for_user(user)

        return Response({
        'payload' : serializer.data, 
        'refresh': str(refresh), 
        'access': str(refresh.access_token) 
        }, status=status.HTTP_200_OK)



class LoginUser(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        password = request.data.get('password')

        try:
            user_data = User.objects.get(email=user_email)
        except User.DoesNotExist:
            return Response({"error": "Account does not exist. Please Register"}, status=status.HTTP_404_NOT_FOUND)


        user = authenticate(email=user_email, password=password)
        if not user:
            return Response({'error': 'Invalid Credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)
        serializer = LoginSerializerData(user_data)

        return Response({
            'message': "login Success",
            'payload': serializer.data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_200_OK)
    


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            if not refresh_token:
                return Response(
                    {'error': 'Refresh token is required'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            token = RefreshToken(refresh_token)
            token.blacklist()
            
            return Response(
                {'message': 'Logout successful'}, 
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {'error': 'Invalid token or logout failed'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        

