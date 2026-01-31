from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from fcm_django.models import FCMDevice
from ..serializers import DeviceSerializer

class RegisterDeviceAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = DeviceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        FCMDevice.objects.update_or_create(
            user=request.user,
            registration_id=serializer.validated_data["registration_id"],
            defaults={
                "type": serializer.validated_data.get("type", "android"),
                "active": True
            }
        )
        return Response({"success": True})
