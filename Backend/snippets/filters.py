import django_filters
from .models import Snippet


class SnippetFilter(django_filters.FilterSet):

    language = django_filters.CharFilter(
        field_name='language',
        lookup_expr='iexact'
    )

    title = django_filters.CharFilter(
        field_name='title',
        lookup_expr='icontains'
    )

    is_public = django_filters.BooleanFilter()

    class Meta:
        model = Snippet

        fields = [
            'language',
            'title',
            'is_public',
        ]
