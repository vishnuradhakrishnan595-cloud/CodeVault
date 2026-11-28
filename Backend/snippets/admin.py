from django.contrib import admin
from .models import Snippet


@admin.register(Snippet)
class SnippetAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'user',
        'language',
        'is_public',
        'created_at',
    )

    list_filter = (
        'language',
        'is_public',
        'created_at',
    )

    search_fields = (
        'title',
        'description',
        'tags',
        'user__username',
    )

    ordering = ('-created_at',)
