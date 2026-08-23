from rest_framework import generics, permissions, filters
from .models import Snippet
from .serializers import SnippetSerializer
from .permissions import IsOwnerOrReadOnly


class SnippetListCreateView(generics.ListCreateAPIView):
    serializer_class = SnippetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Snippet.objects.filter(owner=user) | Snippet.objects.filter(is_private=False)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class SnippetDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SnippetSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        return Snippet.objects.filter(owner=user) | Snippet.objects.filter(is_private=False)


class SnippetSearchView(generics.ListAPIView):
    serializer_class = SnippetSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'code', 'language']

    def get_queryset(self):
        user = self.request.user
        return Snippet.objects.filter(owner=user) | Snippet.objects.filter(is_private=False)