from rest_framework import generics
from user.models import User
from rest_framework.decorators import api_view
from review.models import Review
from rest_framework.response import Response
from django.contrib.auth import login
from rest_framework.reverse import reverse

from rest_framework import status
from rest_framework.views import APIView
from .serializers import UserSerializer, ReviewSerializer, UserSignupSerializer,UserLoginSerializer


class UserListCreateAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class ReviewListCreateAPIView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

class UserSignupAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSignupSerializer

class UserLoginAPIView(APIView):
    permission_classes = []  
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            login(request, user)  # Create authenticated session
            return Response({"message": "Login successful"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    



@api_view(['GET'])
def api_root(request, format=None):
    return Response({
        'users': reverse('user-list-create', request=request, format=format),
        'reviews': reverse('review-list-create', request=request, format=format),
        'signup': reverse('user-signup', request=request, format=format),
         'login': reverse('user-login', request=request, format=format),
    })