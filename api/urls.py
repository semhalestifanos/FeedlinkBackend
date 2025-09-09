from django.urls import path
from .views import (
    api_root,
    UserListCreateAPIView,
    ReviewListCreateAPIView,
    UserSignupAPIView,
    UserLoginAPIView,
    ListingListCreateAPIView,
    ListingCSVUploadAPIView,
   
)

urlpatterns = [
    path('', api_root, name='api-root'),
    path('users/', UserListCreateAPIView.as_view(), name='user-list-create'),
    path('signup/', UserSignupAPIView.as_view(), name='user-signup'),
    path('reviews/', ReviewListCreateAPIView.as_view(), name='review-list-create'),
    path('login/', UserLoginAPIView.as_view(), name='user-login'),
    path('listings/', ListingListCreateAPIView.as_view(), name='listing-list-create'),
    path('listings/upload-csv/', ListingCSVUploadAPIView.as_view(), name='listing-upload-csv'),
    
]