from django.contrib import admin
from django.contrib.auth.models import User  # New
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date')  # Updated
    list_filter = ('published_date', 'author')  # New filter
    search_fields = ('title', 'content')
