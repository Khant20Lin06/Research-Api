from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone

from .models import (
    Category,
    Service,
    FCMDevice,
)


# ==============================
# Category
# ==============================
@admin.register(Category)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


# ==============================
# Service
# ==============================
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "rate", "description", "category", "review")
    search_fields = ("name",)
    list_filter = ("category",)


# ==============================
# FCMDevice
# ==============================
@admin.register(FCMDevice)
class FCMDeviceAdmin(admin.ModelAdmin):
    list_display = ("user", "token", "device_type", "created_at")
    search_fields = ("user",)