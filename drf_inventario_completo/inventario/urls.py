from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def api_root(request):
    return JsonResponse(
        {
            "message": "API de Inventario con Django REST Framework funcionando",
            "endpoints": [
                "/api/categories/",
                "/api/products/",
                "/api/stocks/<id>/",
            ],
        }
    )

urlpatterns = [
    path("", api_root),
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
]
