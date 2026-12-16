from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name='blog-home'),
    path('about/', views.about, name='blog-about'),
    path('post/<int:post_id>/', views.post_detail, name='post-detail'),
    path('user/<str:username>/', views.user_profile, name='user-profile'),
]