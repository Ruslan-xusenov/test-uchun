from django.contrib import admin
from .models import Post

@admin.register(Post)
class POstAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at', 'updated_at')
    search_fields = ('title', 'body')