from rest_framework import generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer

class CategoryListCreate(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ProductListCreate(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        category_id = self.request.query_params.get("category")
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        return queryset

@api_view(["PATCH"])
def update_stock(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({"detail": "Producto no encontrado"}, status=404)

    new_stock = request.data.get("stock")
    if new_stock is None:
        return Response(
            {"detail": "Se requiere el campo 'stock'."},
            status=400,
        )

    product.stock = new_stock
    product.save()
    serializer = ProductSerializer(product)
    return Response(serializer.data)
