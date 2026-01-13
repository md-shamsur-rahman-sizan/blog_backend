from rest_framework import serializers
from .models import BlogPost

class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'content', 'created_at', 'author', 'published', 'updated_at', 'tags', 'category', 'slug', 'views_count', 'likes_count', 'is_featured', 'seo_title', 'seo_description', 'reading_time', 'allow_comments', 'comment_count', 'source_url', 'is_archived', 'language', 'series', 'position', 'external_id', 'rating', 'review_count', 'sponsored', 'sponsor_name', 'sponsor_url', 'content_format', 'template_used', 'custom_css', 'custom_js', 'meta_keywords', 'meta_robots', 'canonical_url', 'published_at', 'modified_at', 'modified_by', 'is_draft', 'preview_image', 'summary', 'highlight_code', 'table_of_contents', 'allow_sharing', 'allow_printing', 'show_author_bio', 'show_related_posts', 'show_social_buttons', 'archived_at', 'archived_by', 'version', 'previous_version', 'is_locked', 'locked_by', 'featured_image', 'subtitle']
        read_only_fields = ['id', 'created_at', 'updated_at', 'views_count', 'likes_count', 'comment_count', 'archived_at', 'archived_by', 'version', 'previous_version', 'is_locked', 'locked_by']