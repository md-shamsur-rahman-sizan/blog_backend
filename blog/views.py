from rest_framework import generics
from .models import BlogPost
from .serializers import BlogPostSerializer

# This view handles GET (list) and POST (create)
class BlogPostListCreate(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
# This view handles GET (retrieve), PUT/PATCH (update), and DELETE (destroy)
class BlogPostDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer