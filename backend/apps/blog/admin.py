from django.contrib import admin

from .models import BlogPost, Category, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_status', 'published_at', 'is_featured')
    list_filter = ('published_status', 'categories', 'tags', 'is_featured')
    search_fields = ('title', 'content')
    autocomplete_fields = ('author', 'categories', 'tags')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('-published_at',)
