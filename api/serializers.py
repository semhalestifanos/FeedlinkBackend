from rest_framework import serializers
from user.models import User
from review.models import Review
from rest_framework.validators import UniqueValidator
from django.contrib.auth import get_user_model 
from django.contrib.auth import authenticate








class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        if not email or not password:
            raise serializers.ValidationError("Email and password are required.")
        
        User = get_user_model()  
        user = authenticate(username=email, password=password)
        if user is None:
             raise serializers.ValidationError("Invalid email or password.")
                
             user = user_obj
        
        attrs['user'] = user
        return attrs



























class ReviewSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Review
        fields = ['review_id', 'buyer', 'producer', 'ratings']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name','email', 'role_choice', 'profile_picture','till_number']
    def validate(self, data):
        role = data.get('role_choice')
        till = data.get('till_number')

        if role == 'producer' and not till:
            raise serializers.ValidationError({'till_number': 'Till number is required for producers.'})
        if role != 'producer' and till:
            raise serializers.ValidationError({'till_number': 'Till number should only be set for  producers.'})
        return data
    



    

class UserSignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id',  'first_name', 'last_name', 'email', 'password', 'role_choice', 'till_number', 'profile_picture']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(
             first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
             email=validated_data['email'],
            password=validated_data['password'],
            role_choice=validated_data.get('role_choice', ''),
            till_number=validated_data.get('till_number', ''),
            profile_picture=validated_data.get('profile_picture', '')
        )
        return user


class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
 

class VerifyCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=4)


class ResetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError("Passwords do not match.")
        return attrs