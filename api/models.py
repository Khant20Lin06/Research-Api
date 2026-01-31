from django.db import models
from django.conf import settings
import uuid

# Create your models here.


# ---------------------------
# Category
# ---------------------------
class Category(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    

# ---------------------------
# Branch
# ---------------------------
class Branch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to="branch/", null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,blank=True,null=True)
    description = models.TextField(blank=True)
    review = models.TextField(blank=True)
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    service = models.CharField(max_length=255, unique=True)
    distance = models.DecimalField(max_digits=10, decimal_places=1)

    def __str__(self):
        return self.name
    

# ---------------------------
# FCMDevice
# ---------------------------
class FCMDevice(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="devices"
    )
    token = models.CharField(max_length=255, unique=True)
    device_type = models.CharField(
        max_length=10,
        choices=(("android", "Android"), ("ios", "iOS")),
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.device_type}"