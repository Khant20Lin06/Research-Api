from django.urls import path

from .views.category_views import (
    CategoryListCreateAPIView,
    CategoryDetailAPIView,
)

from .views.services_views import (
    ServiceListCreateAPIView,
    ServiceDetailAPIView,
    ServiceByCategoryView,
)


from .views.deviceAPI_views import (
    RegisterDeviceAPIView,
)



urlpatterns = [
    # ================== Category ==================
    path("category/", CategoryListCreateAPIView.as_view(), name="category-list/create"),
    path("category/<int:pk>/", CategoryDetailAPIView.as_view(), name="category-detail/update/delete"),

    # ================== Service ==================
    path("services/", ServiceListCreateAPIView.as_view(), name="service-list/create"),
    path("services/<int:pk>/", ServiceDetailAPIView.as_view(), name="service-detail/update/delete"),
    path("reginState/country/<uuid:id>/", ServiceByCategoryView.as_view(), name="service-by-category"),

    path("devices/register/", RegisterDeviceAPIView.as_view()),

]
