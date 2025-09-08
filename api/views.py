from rest_framework import generics
from user.models import User
from review.models import Review
from .serializers import UserSerializer, ReviewSerializer

# List and create users..............................
class UserListCreateAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

# List and create reviews......................
class ReviewListCreateAPIView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse

@api_view(['GET'])
def api_root(request, format=None):
    return Response({
        'users': reverse('user-list-create', request=request, format=format),
        'reviews': reverse('review-list-create', request=request, format=format),
        
    })