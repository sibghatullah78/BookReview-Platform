from rest_framework import generics, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Review
from .serializers import ReviewSerializer
from .pagination import ReviewPagination


class ReviewListCreateView(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer
    pagination_class = ReviewPagination
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['rating']
    
    def get_queryset(self):
        book_id = self.kwargs.get('book_id')
        queryset = Review.objects.filter(book_id=book_id).select_related('user')
        return queryset.order_by('-rating', '-created_at')
    
    def perform_create(self, serializer):
        book_id = self.kwargs.get('book_id')
        serializer.save(user=self.request.user, book_id=book_id)
    
    def create(self, request, *args, **kwargs):
        try:
            return super().create(request, *args, **kwargs)
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )