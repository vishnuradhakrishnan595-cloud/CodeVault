from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.exceptions import PermissionDenied

from .models import Snippet
from .serializers import SnippetSerializer
from .filters import SnippetFilter


class SnippetViewSet(viewsets.ModelViewSet):

    serializer_class = SnippetSerializer

    permission_classes = [IsAuthenticatedOrReadOnly]

    filterset_class = SnippetFilter

    search_fields = [
        'title',
        'description',
        'code',
        'tags',
    ]

    ordering_fields = [
        'created_at',
        'updated_at',
        'title',
    ]

    def get_queryset(self):

        if not self.request.user.is_authenticated:
            return Snippet.objects.filter(is_public=True)

        return Snippet.objects.filter(
            models.Q(is_public=True) |
            models.Q(user=self.request.user)
        ).distinct()

    def perform_create(self, serializer):

        if not self.request.user.is_authenticated:
            raise PermissionDenied(
                "Login required to create snippets."
            )

        serializer.save(user=self.request.user)

    def perform_update(self, serializer):

        if serializer.instance.user != self.request.user:
            raise PermissionDenied(
                "You cannot edit another user's snippet."
            )

        serializer.save()

    def perform_destroy(self, instance):

        if instance.user != self.request.user:
            raise PermissionDenied(
                "You cannot delete another user's snippet."
            )

        instance.delete()
