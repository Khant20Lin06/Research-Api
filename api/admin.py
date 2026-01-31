from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone

from .models import (
    Category,
    Branch,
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
# Branch
# ==============================
@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "rate", "description", "category", "review", "image", "service", "distance")
    search_fields = ("name",)
    list_filter = ("category",)


# ==============================
# FCMDevice
# ==============================
@admin.register(FCMDevice)
class FCMDeviceAdmin(admin.ModelAdmin):
    list_display = ("user", "token", "device_type", "created_at")