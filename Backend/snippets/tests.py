from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient

from .models import Snippet


class SnippetAPITest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='vishnu',
            password='testpassword123'
        )

        self.client = APIClient()

        self.client.force_authenticate(user=self.user)

    def test_create_snippet(self):

        data = {
            'title': 'Python Hello World',
            'description': 'First Python snippet',
            'code': 'print("Hello World")',
            'language': 'python',
            'tags': 'python, beginner',
            'is_public': True,
        }

        response = self.client.post(
            '/api/snippets/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, 201)

    def test_get_snippets(self):

        Snippet.objects.create(
            user=self.user,
            title='Test Snippet',
            code='print("Test")',
            language='python'
        )

        response = self.client.get('/api/snippets/')

        self.assertEqual(response.status_code, 200)

    def test_delete_snippet(self):

        snippet = Snippet.objects.create(
            user=self.user,
            title='Delete Test',
            code='print("Delete")',
            language='python'
        )

        response = self.client.delete(
            f'/api/snippets/{snippet.id}/'
        )

        self.assertEqual(response.status_code, 204)
