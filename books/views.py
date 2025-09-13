from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from django.db.models import Avg, Count

from .models import Book
from .serializers import BookSerializer, BookSummarySerializer
from .filters import BookFilter
from drf_spectacular.utils import extend_schema
from .serializers import BookSummarySerializer, ActiveReviewerSerializer, MostActiveReviewerSerializer



class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = BookFilter
    search_fields = ['title', 'author', 'isbn']
    ordering_fields = ['title', 'author', 'published_date', 'created_at']
    ordering = ['title']


class BookDetailView(generics.RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


@api_view(['GET'])
def top_rated_books(request):
    limit = int(request.GET.get('limit', 3))
    
    books = Book.objects.annotate(
        avg_rating=Avg('reviews__rating'),
        review_count=Count('reviews')
    ).filter(
        review_count__gt=0
    ).order_by('-avg_rating')[:limit]
    
    serializer = BookSummarySerializer(books, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def active_reviewers(request):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    min_reviews = int(request.GET.get('min_reviews', 5))
    
    active_users = User.objects.annotate(
        review_count=Count('reviews')
    ).filter(
        review_count__gt=min_reviews
    ).values('username', 'review_count').order_by('-review_count')
    
    return Response(active_users)


@api_view(['GET'])
def most_active_reviewer(request):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    most_active = User.objects.annotate(
        review_count=Count('reviews')
    ).order_by('-review_count').values('username', 'review_count').first()
    
    return Response(most_active)
@extend_schema(responses=BookSummarySerializer(many=True))
@api_view(['GET'])
def top_rated_books(request):
    limit = int(request.GET.get('limit', 3))
    books = Book.objects.annotate(
        avg_rating=Avg('reviews__rating'),
        review_count=Count('reviews')
    ).filter(
        review_count__gt=0
    ).order_by('-avg_rating')[:limit]
    
    serializer = BookSummarySerializer(books, many=True)
    return Response(serializer.data)


@extend_schema(responses=ActiveReviewerSerializer(many=True))
@api_view(['GET'])
def active_reviewers(request):
    User = get_user_model()
    min_reviews = int(request.GET.get('min_reviews', 5))

    active_users = User.objects.annotate(
        review_count=Count('reviews')
    ).filter(
        review_count__gt=min_reviews
    )

    serializer = ActiveReviewerSerializer(active_users, many=True)
    return Response(serializer.data)


@extend_schema(responses=MostActiveReviewerSerializer)
@api_view(['GET'])
def most_active_reviewer(request):
    User = get_user_model()

    most_active = User.objects.annotate(
        review_count=Count('reviews')
    ).order_by('-review_count').first()

    serializer = MostActiveReviewerSerializer(most_active)
    return Response(serializer.data)
