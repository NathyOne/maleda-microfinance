from rest_framework import serializers

from .models import BlogPost, Category, Tag


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug', 'description')


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id', 'name', 'slug')


class BlogPostSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.get_full_name', read_only=True)
    categories = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        many=True,
        required=False,
    )
    tags = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        required=False,
    )
    category_details = CategorySerializer(source='categories', read_only=True, many=True)
    tag_details = TagSerializer(source='tags', read_only=True, many=True)

    class Meta:
        model = BlogPost
        fields = (
            'id',
            'title',
            'slug',
            'excerpt',
            'content',
            'author',
            'author_name',
            'featured_image',
            'categories',
            'tags',
            'category_details',
            'tag_details',
            'published_status',
            'published_at',
            'is_featured',
            'created_at',
            'updated_at',
        )
        read_only_fields = (
            'slug',
            'author',
            'published_at',
            'created_at',
            'updated_at',
        )

