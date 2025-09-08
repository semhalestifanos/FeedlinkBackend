from django.urls import path
from .views import  api_root, UserListCreateAPIView, ReviewListCreateAPIView

urlpatterns = [
    path('', api_root, name='api-root'),
    path('users/', UserListCreateAPIView.as_view(), name='user-list-create'),
    path('reviews/', ReviewListCreateAPIView.as_view(), name='review-list-create'),
    
  

]
