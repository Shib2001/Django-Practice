from . import views
from django.urls import path, re_path

urlpatterns = [
    path('', views.home, name='blog-home'),
    path('about/', views.about, name='blog-about'),
    # Allow a post to be opened directly by ID, with or without a trailing slash.
    re_path(r'^(?P<post_id>[0-9]+)/?$', views.post_detail, name='post-detail-by-id'),
    path('post/<int:post_id>/', views.post_detail, name='post-detail'),
    path('user/<str:username>/', views.user_profile, name='user-profile'),
    # Match /blog/post/year/2024/ and pass the four-digit year to the archive view.
    re_path(r'^post/year/(?P<year>[0-9]{4})/$', views.year_archive, name='blog-year-archive'),
]