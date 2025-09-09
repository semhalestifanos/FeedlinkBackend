
from django.urls import path
from .views import (
    api_root,
    UserListCreateAPIView,
    ReviewListCreateAPIView,
    UserSignupAPIView,
    UserLoginAPIView,
    ForgotPasswordView,
    VerifyCodeView,
    ResetPasswordView,
)

urlpatterns = [
    path('', api_root, name='api-root'),
    path('users/', UserListCreateAPIView.as_view(), name='user-list-create'),
    path('reviews/', ReviewListCreateAPIView.as_view(), name='review-list-create'),
    path('signup/', UserSignupAPIView.as_view(), name='user-signup'),
    path('login/', UserLoginAPIView.as_view(), name='user-login'),
    path('forgotpassword/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('verifycode/', VerifyCodeView.as_view(), name='verify-code'),
    path('resetpassword/', ResetPasswordView.as_view(), name='reset-password'),
]