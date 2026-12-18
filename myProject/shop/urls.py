from . import views
from django.urls import path, re_path

urlpatterns = [
    path('', views.home, name='Shop-home'),
    path('products/', views.products, name='Shop-products'),
    path('product/<int:product_id>/', views.product_detail, name='product-detail'),
    # Match a product name (anything except a slash), e.g. /shop/product/shiv/.
    re_path(r'^product/(?P<product_name>[^/]+)/$', views.product_detail_by_name, name='product-detail-by-name'),
    path('category/<str:category_name>/<int:category_id>/', views.product_category, name='product-category'),
]