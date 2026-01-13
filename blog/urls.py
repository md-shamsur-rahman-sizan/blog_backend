from django.urls import path
from .views import BlogPostDetail, BlogPostListCreate

urlpatterns = [
    path('blogposts/', BlogPostListCreate.as_view(), name='blogpost-list'),
    path('blogposts/<int:pk>/', BlogPostDetail.as_view(), name='blogpost-detail'),
]