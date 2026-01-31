from rest_framework import generics, status, filters
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q

from ..models import Category
from ..serializers import CategorySerializer
from rest_framework.pagination import PageNumberPagination


# ======================================================
# Custom Pagination
# ======================================================
class Pagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 1000

    def get_paginated_response(self, data):
        total_pages = self.page.paginator.num_pages

        return Response({
            "success": True,
            "count": self.page.paginator.count,
            "total_pages": total_pages,
            "next": self.get_next_link(),
            "previous": self.get_previous_link(),
            "results": data,
        })


# ======================================================
# 🔥 Category List + Search + Pagination
# ======================================================
class CategoryListCreateAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    pagination_class = Pagination

    def get_queryset(self):
        queryset = Category.objects.all().order_by("name")
        search = self.request.GET.get("search", "").strip()

        if search:
            queryset = queryset.filter(Q(name__icontains=search))

        return queryset

    def create(self, request, *args, **kwargs):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Category created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "message": "Failed to create Category",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


# ======================================================
# 🔥 Retrieve / Update / Delete
# ======================================================
class CategoryDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = "pk"

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [AllowAny()]

    # --- Custom Retrieve Response ---
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return Response({
            "message": "Category retrieved successfully",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    # --- Custom Update Response ---
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", request.method == "PATCH")
        instance = self.get_object()

        serializer = CategorySerializer(instance, data=request.data, partial=partial)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Category updated successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        return Response({
            "message": "Failed to update Category",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    # --- Custom Delete Response ---
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()

        return Response({
            "message": "Category deleted successfully"
        }, status=status.HTTP_204_NO_CONTENT)
