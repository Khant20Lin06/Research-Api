from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    Branch, Category,
)
from fcm_django.models import FCMDevice


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class BranchSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Branch
        fields = ["id", "name", "description", "rate", "review", "category", "image", "distance", "service"]


class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FCMDevice
        fields = ["registration_id", "type"]
 