from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    avg_rating = serializers.DecimalField(
        max_digits=3, decimal_places=2, read_only=True
    )
    review_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Book
        fields = [
            'id', 'title', 'author', 'published_date', 
            'isbn', 'avg_rating', 'review_count', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class BookSummarySerializer(serializers.ModelSerializer):
    avg_rating = serializers.DecimalField(
        max_digits=3, decimal_places=2, read_only=True
    )
    review_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'avg_rating', 'review_count']
class BookSummarySerializer(serializers.ModelSerializer):
    avg_rating = serializers.FloatField()
    review_count = serializers.IntegerField()

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'avg_rating', 'review_count']


class ActiveReviewerSerializer(serializers.Serializer):
    username = serializers.CharField()
    review_count = serializers.IntegerField()


class MostActiveReviewerSerializer(serializers.Serializer):
    username = serializers.CharField()
    review_count = serializers.IntegerField()