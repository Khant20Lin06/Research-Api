from django.urls import path

from .views.category_views import (
    CategoryListCreateAPIView,
    CategoryDetailAPIView,
)

from .views.branch_views import (
    BranchListCreateAPIView,
    BranchDetailAPIView,
    BranchByCategoryView,
)


from .views.deviceAPI_views import (
    RegisterDeviceAPIView,
)



urlpatterns = [
    # ================== Category ==================
    path("category/", CategoryListCreateAPIView.as_view(), name="category-list/create"),
    path("category/<int:pk>/", CategoryDetailAPIView.as_view(), name="category-detail/update/delete"),

    # ================== Branch ==================
    path("branch/", BranchListCreateAPIView.as_view(), name="branch-list/create"),
    path("branch/<int:pk>/", BranchDetailAPIView.as_view(), name="branch-detail/update/delete"),
    path("branch/category/<uuid:id>/", BranchByCategoryView.as_view(), name="branch-by-category"),

    path("devices/register/", RegisterDeviceAPIView.as_view()),

]
