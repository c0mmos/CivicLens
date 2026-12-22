from rest_framework import generics
from .serializers import RegistrationSerializer, AuthenticationSerializer
from rest_framework.response import Response
from rest_framework import status
from .permissions import IsAnonymousUser
from accounts.models import User
from django.contrib.auth import login

class RegistrationApiView(generics.GenericAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [IsAnonymousUser]

    def post(self, request, *args, **kwargs):
        serializer = RegistrationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            user = User.objects.get(email=serializer.validated_data['email'])
            data = {
                'message': 'Registration successful.',
                'user': {
                    'id': user.id,
                    'email': user.email
                },
                'next_step': 'verify_user'
            }

            return Response(data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AuthenticationApiView(generics.GenericAPIView):
    serializer_class = AuthenticationSerializer
    permission_classes = [IsAnonymousUser]

    def post(self, request, *args, **kwargs):
        serializer = AuthenticationSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.validated_data['user']
            login(request, user)
            data = {
                "message": "Authentication successful.",
                "user": {
                    "id": user.id,
                    "email": user.email
                }
            }
            return Response(data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
