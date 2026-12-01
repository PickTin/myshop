from . import views
from django.urls import path

app_name = "api"

urlpatterns = [
    path("api/products/", views.api_products, name="api_products"),
]