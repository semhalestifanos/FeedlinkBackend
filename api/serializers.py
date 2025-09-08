# api/serializers.py

from rest_framework import serializers
from user.models import User
from review.models import Review


from user.models import User


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['review_id', 'buyer', 'producer', 'ratings']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['user_id', 'name', 'email', 'profile_picture', 'role_choice', 'till_number', 'created_at', 'updated_at']

    def validate(self, data):
        role = data.get('role_choice')
        till = data.get('till_number')

        if role == 'vendor' and not till:
            raise serializers.ValidationError({'till_number': 'Till number is required for vendors.'})
        if role != 'vendor' and till:
            raise serializers.ValidationError({'till_number': 'Till number should only be set for vendors.'})
        return data