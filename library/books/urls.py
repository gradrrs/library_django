from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.BookListView.as_view(), name='book_list'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('books/new/', views.BookCreateView.as_view(), name='book_create'),
    path('books/<int:book_id>/', views.BookUpdateView.as_view(), name='book_update'),
    path('books/<int:book_id>/delete/', views.BookDeleteView.as_view(), name='book_delete'),
    path('authors/', views.AuthorListAPI.as_view(), name='author_list_api'),
    path('authors/<int:author_id>/', views.AuthorDetailAPI.as_view(), name='author_detail_api'),
    path('authors/html/', views.AuthorListView.as_view(), name='author_list'),
    path('authors/html/new/', views.AuthorCreateView.as_view(), name='author_create'),
    path('authors/autocomplete/', views.author_autocomplete, name='author_autocomplete'),

]