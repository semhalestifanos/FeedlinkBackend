# api/views.py

from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.reverse import reverse
from django.contrib.auth import login
from django.db import transaction
from django.utils import timezone
import csv
from io import StringIO

# Import models
from inventory.models import Listing
from user.models import User
from review.models import Review

# Import serializers
from .serializers import (
    UserSerializer,
    ReviewSerializer,
    UserSignupSerializer,
    UserLoginSerializer,
    ListingSerializer,
    CSVUploadSerializer,
)

# Import JWT
from rest_framework_simplejwt.tokens import RefreshToken


# -----------------------------
# User & Review Views
# -----------------------------

class UserListCreateAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]  # Or IsAuthenticated if you prefer


class ReviewListCreateAPIView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [AllowAny]


class UserSignupAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSignupSerializer
    permission_classes = [AllowAny]


class UserLoginAPIView(generics.GenericAPIView):
    serializer_class = UserLoginSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']

            # Generate JWT access token
            refresh = RefreshToken.for_user(user)
            return Response({
                'token': str(refresh.access_token),
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# -----------------------------
# Listing Views
# -----------------------------

class ListingListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role_choice == 'vendor':
            return Listing.objects.filter(producer=user)
        # Optionally allow non-vendors to see available listings
        return Listing.objects.filter(status='available')  # ← Optional: public view

    def perform_create(self, serializer):
        user = self.request.user
        if not user.is_authenticated:
            raise PermissionError("Authentication required.")
        if user.role_choice != 'vendor':
            raise PermissionError("Only vendors can create listings.")
        serializer.save(producer=user)


class ListingCSVUploadAPIView(generics.GenericAPIView):
    parser_classes = [MultiPartParser, FormParser]
    permission_classes = [IsAuthenticated]
    serializer_class = CSVUploadSerializer

    def post(self, request):
        user = request.user
        if user.role_choice != 'vendor':
            return Response(
                {"error": "Permission denied. Vendors only."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = CSVUploadSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        rows, errors = serializer.parse_csv()
        if errors:
            return Response({"errors": errors}, status=status.HTTP_400_BAD_REQUEST)

        created_ids = []
        try:
            with transaction.atomic():
                for row in rows:
                    listing = Listing.objects.create(
                        producer=user,
                        product_type=row['product_type'],
                        category=row['category'],
                        quantity=row['quantity'],
                        original_price=row['original_price'],
                        expiry_date=row['expiry_date'],
                        discounted_price=row['discounted_price'],
                        image_url=row['image_url'],
                        upload_method='csv',
                        pickup_window_duration=row['pickup_window_duration'],
                    )
                    created_ids.append(listing.listing_id)
        except Exception as e:
            return Response(
                {"error": "Failed to create listings.", "detail": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response({
            "message": f"Created {len(created_ids)} listing(s).",
            "listing_ids": created_ids
        }, status=status.HTTP_201_CREATED)


# -----------------------------
# API Root
# -----------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def api_root(request, format=None):
    return Response({
        'users': reverse('user-list-create', request=request, format=format),
        'reviews': reverse('review-list-create', request=request, format=format),
        'signup': reverse('user-signup', request=request, format=format),
        'login': reverse('user-login', request=request, format=format),
        'listings': reverse('listing-list-create', request=request, format=format),
        'upload_csv': reverse('listing-upload-csv', request=request, format=format),
    })