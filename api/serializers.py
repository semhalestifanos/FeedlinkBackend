# api/serializers.py

# --- MUST-HAVE IMPORTS ---
from rest_framework import serializers  # ✅ This was missing!
from user.models import User
from review.models import Review
from inventory.models import Listing  # ✅ Your model is in 'inventory' app
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate
import csv
from io import StringIO
from django.utils import timezone


# =============================
# 1. User & Review Serializers
# =============================

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['review_id', 'buyer', 'producer', 'ratings']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', 'role_choice', 'profile_picture', 'till_number']

    def validate(self, data):
        role = data.get('role_choice')
        till = data.get('till_number')

        if role == 'vendor' and not till:
            raise serializers.ValidationError({'till_number': 'Till number is required for vendors.'})
        if role != 'vendor' and till:
            raise serializers.ValidationError({'till_number': 'Till number should only be set for vendors.'})
        return data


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
            try:
                user_obj = User.objects.get(email=email)
            except User.DoesNotExist:
                raise serializers.ValidationError("Invalid email or password.")
            if not user_obj.check_password(password):
                raise serializers.ValidationError("Invalid email or password.")
            user = user_obj

        attrs['user'] = user
        return attrs


class UserSignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', 'password', 'role_choice', 'till_number', 'profile_picture']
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


# =============================
# 2. Listing Serializer (Manual)
# =============================

class ListingSerializer(serializers.ModelSerializer):
    # Keep listing_id, status, etc.
    listing_id = serializers.CharField(read_only=True)
    status = serializers.CharField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    # Add image field
    image = serializers.ImageField(required=False, allow_null=True)

    class Meta:
        model = Listing
        fields = [
            'listing_id', 'producer',
            'product_type', 'category', 'quantity',
            'original_price', 'expiry_date', 'discounted_price',
            'image',  # ← Use 'image', not 'image_url'
            'status', 'created_at', 'updated_at',
            'upload_method', 'pickup_window_duration'
        ]
        extra_kwargs = {
            'producer': {'required': False},
        }

    def validate(self, attrs):
        # Your existing validation
        request = self.context['request']
        user = request.user

        if not user.is_authenticated or user.role_choice != 'vendor':
            raise serializers.ValidationError("Only vendors can create listings.")

        now = timezone.now()
        if attrs.get('pickup_window_duration') and attrs['pickup_window_duration'] <= now:
            raise serializers.ValidationError("Pickup window must be in the future.")
        if attrs.get('expiry_date') and attrs['expiry_date'] < now.date():
            raise serializers.ValidationError("Expiry date cannot be in the past.")
        if attrs.get('discounted_price') > attrs.get('original_price'):
            raise serializers.ValidationError("Discounted price cannot exceed original price.")

        return attrs

    def create(self, validated_data):
        validated_data['producer'] = self.context['request'].user
        return super().create(validated_data)

# =============================
# 3. CSV Upload Serializer
# =============================

class CSVUploadSerializer(serializers.Serializer):
    csv_file = serializers.FileField()

    def validate_csv_file(self, value):
        if not value.name.endswith('.csv'):
            raise serializers.ValidationError("Only CSV files are allowed.")
        if value.size > 5 * 1024 * 1024:  # 5MB
            raise serializers.ValidationError("File too large (max 5MB).")
        return value

    def parse_csv(self):
        file = self.validated_data['csv_file']
        file.seek(0)
        decoded = file.read().decode('utf-8')
        reader = csv.DictReader(StringIO(decoded))

        rows = []
        errors = []

        for line_num, row in enumerate(reader, start=2):
            try:
                cleaned = self.validate_row(row, line_num)
                rows.append(cleaned)
            except serializers.ValidationError as e:
                errors.append({f"line {line_num}": e.detail})
        return rows, errors

    def validate_row(self, row, line_num):
        required = [
            'product_type', 'category', 'quantity', 'original_price',
            'expiry_date', 'discounted_price', 'pickup_window_duration'
        ]
        missing = [f for f in required if not row.get(f)]
        if missing:
            raise serializers.ValidationError({"missing_fields": f"Missing: {', '.join(missing)}"})

        if row['product_type'] not in dict(Listing.PRODUCT_TYPE_CHOICES):
            raise serializers.ValidationError({"product_type": "Invalid value."})
        if row['category'] not in dict(Listing.CATEGORY_CHOICES):
            raise serializers.ValidationError({"category": "Invalid category."})

        try:
            qty = float(row['quantity'])
            if qty <= 0: raise ValueError
        except ValueError:
            raise serializers.ValidationError({"quantity": "Must be positive."})
        try:
            orig = float(row['original_price'])
            if orig < 0: raise ValueError
        except ValueError:
            raise serializers.ValidationError({"original_price": "Must be non-negative."})
        try:
            disc = float(row['discounted_price'])
            if disc < 0 or disc > orig: raise ValueError
        except ValueError:
            raise serializers.ValidationError({"discounted_price": "Must be >= 0 and <= original_price."})

        try:
            expiry_date = serializers.DateField().to_internal_value(row['expiry_date'])
        except:
            raise serializers.ValidationError({"expiry_date": "Invalid date format (YYYY-MM-DD)."})

        try:
            pickup_dt = serializers.DateTimeField().to_internal_value(row['pickup_window_duration'])
            if pickup_dt <= timezone.now():
                raise serializers.ValidationError({"pickup_window_duration": "Must be in the future."})
        except:
            raise serializers.ValidationError({"pickup_window_duration": "Invalid datetime format (ISO)."})

        return {
            'product_type': row['product_type'],
            'category': row['category'],
            'quantity': qty,
            'original_price': orig,
            'expiry_date': expiry_date,
            'discounted_price': disc,
            'image_url': row.get('image_url') or None,
            'pickup_window_duration': pickup_dt,
        }