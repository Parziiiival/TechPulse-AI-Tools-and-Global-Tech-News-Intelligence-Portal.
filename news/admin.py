from django.contrib import admin
from .models import News


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'tool', 'author', 'status']
    list_filter = ['status', 'tool']
    search_fields = ['title', 'content', 'author']