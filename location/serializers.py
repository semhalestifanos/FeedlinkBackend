


# from rest_framework import serializers
# from .models import UserLocation
# from .utils import geocode_address
# class UserLocationSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = UserLocation
#         fields = "__all__"
#     def create(self, validated_data):
#         user = self.context['request'].user 
#         if user.role != 'producer':
#             raise serializers.ValidationError("Only producers can save an address.")
#         address = validated_data.get("address", "")
#         if address:
#             lat, lon = geocode_address(address)
#             validated_data["latitude"] = lat
#             validated_data["longitude"] = lon
#         location = super().create(validated_data)
#         # Sync with User
#         user.address = location.address
#         user.latitude = location.latitude
#         user.longitude = location.longitude
#         user.save()
#         return location
#     def update(self, instance, validated_data):
#         user = self.context['request'].user
#         if user.role != 'producer':
#             raise serializers.ValidationError("Only producers can update an address.")
#         address = validated_data.get("address", instance.address)
#         if address and address != instance.address:
#             lat, lon = geocode_address(address)
#             validated_data["latitude"] = lat
#             validated_data["longitude"] = lon
#         location = super().update(instance, validated_data)
#         # Sync with User
#         user.address = location.address
#         user.latitude = location.latitude
#         user.longitude = location.longitude
#         user.save()
#         return location