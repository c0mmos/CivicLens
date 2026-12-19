from django.contrib import admin
from .models import Post, Category

# Register your models here.

class PostAdmin(admin.ModelAdmin):
    model = Post
    list_display = ('title', 'author', 'category', 'status', 'image', 'created_at')
    list_filter = ('author', 'category', 'status')
    search_fields = ('title', 'content')
    ordering = ('created_at', )


admin.site.register(Post, PostAdmin)
admin.site.register(Category)