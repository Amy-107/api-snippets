from django.urls import path
from .views import SnippetListCreateView, SnippetDetailView, SnippetSearchView

urlpatterns = [
    path('snippets/', SnippetListCreateView.as_view(), name='snippet-list-create'),
    path('snippets/search/', SnippetSearchView.as_view(), name='snippet-search'),
    path('snippets/<int:pk>/', SnippetDetailView.as_view(), name='snippet-detail'),
]