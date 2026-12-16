from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name='Shop-home'),
    path('products/', views.products, name='Shop-products'),
]