from django.urls import path
from .views import CategoryListCreate, ProductListCreate, update_stock

urlpatterns = [
    path("categories/", CategoryListCreate.as_view(), name="category-list"),
    path("products/", ProductListCreate.as_view(), name="product-list"),
    path("stocks/<int:pk>/", update_stock, name="update-stock"),
]
