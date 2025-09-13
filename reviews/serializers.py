from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)
    book_title = serializers.CharField(source='book.title', read_only=True)
    
    class Meta:
        model = Review
        fields = [
            'id', 'user', 'user_name', 'book', 'book_title', 
            'rating', 'review_text', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'user_name', 'book', 'book_title', 'created_at', 'updated_at']
    
    def validate(self, data):
        # Get user and book from context instead of request data
        request = self.context.get('request')
        view = self.context.get('view')
        
        if request and view:
            user = request.user
            book_id = view.kwargs.get('book_id')
            
            # Check for duplicate review
            if self.instance is None and Review.objects.filter(user=user, book_id=book_id).exists():
                raise serializers.ValidationError(
                    "You have already reviewed this book."
                )
        
        return data