from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Snippet


class SnippetPermissionTests(APITestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(username='user1', password='pass1234')
        self.user2 = User.objects.create_user(username='user2', password='pass1234')

        self.public_snippet = Snippet.objects.create(
            title='Public Snippet',
            code='print("hello")',
            language='python',
            is_private=False,
            owner=self.user1
        )

        self.private_snippet = Snippet.objects.create(
            title='Private Snippet',
            code='print("secret")',
            language='python',
            is_private=True,
            owner=self.user1
        )

    def test_unauthenticated_user_cannot_access(self):
        response = self.client.get('/api/snippets/')
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])

    def test_owner_can_see_private_snippet(self):
        self.client.force_login(self.user1)
        response = self.client.get('/api/snippets/')
        titles = [s['title'] for s in response.data]
        self.assertIn('Private Snippet', titles)

    def test_other_user_cannot_see_private_snippet(self):
        self.client.force_login(self.user2)
        response = self.client.get('/api/snippets/')
        titles = [s['title'] for s in response.data]
        self.assertNotIn('Private Snippet', titles)

    def test_other_user_cannot_delete_snippet(self):
        self.client.force_login(self.user2)
        response = self.client.delete(f'/api/snippets/{self.public_snippet.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_search_returns_results(self):
        self.client.force_login(self.user1)
        response = self.client.get('/api/snippets/search/?search=Public')
        self.assertEqual(response.status_code, status.HTTP_200_OK)