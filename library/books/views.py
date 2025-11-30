from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView, DetailView
from django.http import JsonResponse
from django.urls import reverse_lazy
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book, Author
from .serializers import AuthorSerializer
from django.http import JsonResponse
from django.db.models import Q

class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'

class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'

class BookCreateView(View):
    def get(self, request):
        return render(request, 'books/book_form.html', {
            'title': 'Добавить книгу'
        })

    def post(self, request):
        try:
            author, created = Author.objects.get_or_create(
                first_name=request.POST['author_first_name'],
                last_name=request.POST['author_last_name']
            )
            
            book = Book.objects.create(
                title=request.POST['title'],
                author=author,  
                isbn=request.POST['isbn'],
                publication_year=request.POST['publication_year'],
                genres=request.POST['genres'],
                co_authors=request.POST.get('co_authors', ''),
                summary=request.POST.get('summary', '')
            )
            return redirect('book_list')
        except Exception as e:
            return render(request, 'books/book_form.html', {
                'title': 'Добавить книгу',
                'error': str(e)
            })

class BookUpdateView(View):
    def get(self, request, book_id):
        book = get_object_or_404(Book, id=book_id)
        authors = Author.objects.all()
        return render(request, 'books/book_form.html', {
            'book': book,
            'authors': authors,
            'title': 'Редактировать книгу'
        })

    def post(self, request, book_id):
        try:
            book = get_object_or_404(Book, id=book_id)
            book.title = request.POST['title']
            book.author_id = request.POST['author']
            book.isbn = request.POST['isbn']
            book.publication_year = request.POST['publication_year']
            book.genres = request.POST['genres']
            book.co_authors = request.POST.get('co_authors', '')
            book.summary = request.POST.get('summary', '')
            book.save()
            return redirect('book_detail', book_id=book.id)
        except Exception as e:
            authors = Author.objects.all()
            return render(request, 'books/book_form.html', {
                'book': book,
                'authors': authors,
                'title': 'Редактировать книгу',
                'error': str(e)
            })

class BookDeleteView(View):
    def post(self, request, book_id):
        book = get_object_or_404(Book, id=book_id)
        book.delete()
        return redirect('book_list')
    
class AuthorListAPI(APIView):
    def get(self, request):
        authors = Author.objects.all()
        serializer = AuthorSerializer(authors, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AuthorDetailAPI(APIView):
    def get(self, request, author_id):
        author = get_object_or_404(Author, id=author_id)
        serializer = AuthorSerializer(author)
        return Response(serializer.data)
    
    def put(self, request, author_id):
        author = get_object_or_404(Author, id=author_id)
        serializer = AuthorSerializer(author, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, author_id):
        author = get_object_or_404(Author, id=author_id)
        author.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    


class AuthorListView(ListView):
    model = Author
    template_name = 'books/author_list.html'
    context_object_name = 'authors'

class AuthorCreateView(View):
    def get(self, request):
        return render(request, 'books/author_form.html', {
            'title': 'Добавить автора'
        })

    def post(self, request):
        try:
            author = Author.objects.create(
                first_name=request.POST['first_name'],
                last_name=request.POST['last_name'],
                bio=request.POST.get('bio', ''),
                birth_date=request.POST.get('birth_date') or None
            )
            return redirect('author_list')
        except Exception as e:
            return render(request, 'books/author_form.html', {
                'title': 'Добавить автора',
                'error': str(e)
            })

def author_autocomplete(request):
    query = request.GET.get('q', '')
    authors = Author.objects.filter(
        Q(first_name__icontains=query) | Q(last_name__icontains=query)
    )[:10]
    
    authors_data = []
    for author in authors:
        authors_data.append({
            'id': author.id,
            'full_name': f"{author.first_name} {author.last_name}",
            'first_name': author.first_name,
            'last_name': author.last_name
        })
    
    return JsonResponse(authors_data, safe=False)