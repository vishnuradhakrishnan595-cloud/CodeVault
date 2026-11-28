from rest_framework import serializers
from .models import Snippet


class SnippetSerializer(serializers.ModelSerializer):

    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Snippet

        fields = [
            'id',
            'user',
            'username',
            'title',
            'description',
            'code',
            'language',
            'tags',
            'is_public',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'user',
            'username',
            'created_at',
            'updated_at',
        ]
