
from django.urls import include, path
from . import views

app_name="catalog"

product_patterns = [
    path('', views.product_detail, name="product_detail"),
    path('reviews/', views.product_reviews, name="product_reviews"),
]

urlpatterns = [
    path('api/v1/', include('catalog.api_urls')),

    path('', views.home, name="home"),
    path('about/', views.about, name="about"),
    path('contacts/', views.contacts, name="contacts"),
    path('delivery/', views.delivery, name="delivery"),
    path('catalog/', views.product_list, name="catalog"),
    path('request-info/', views.request_info, name="info"),
    path('search/', views.search, name="search"),
    path("feedback/", views.feedback, name="feedback"),
    path("search/last", views.last_search, name="last_search"),
    path("api/products/", views.api_products, name="api_products"),
    path("api/stats/", views.api_stats, name="api_stats"),
    path("prices.csv", views.price_csv, name="price_csv"),

    path('products/<int:product_id>/', views.product_detail, name="product_detail"),
    path('products/<int:product_id>/reviews/', views.product_reviews, name="product_reviews"),

      
    path('products/', views.product_list, name="products"),
    path('products/<int:product_id>/', include(product_patterns)),

    path("category/<slug:category_slug>/", views.category, name="category"),
    path('checkout/', views.checkout, name="checkout"),
]
