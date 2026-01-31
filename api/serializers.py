from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    Service, Category,
)
from fcm_django.models import FCMDevice


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class ServiceSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Service
        fields = ["id", "name", "description", "rate", "review", "category"]


class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FCMDevice
        fields = ["registration_id", "type"]
 