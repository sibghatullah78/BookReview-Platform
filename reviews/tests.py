from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model

from books.models import Book
from .models import Review

User = get_user_model()


class ReviewTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser', 
            email='test@example.com', 
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        
        self.book = Book.objects.create(
            title='Test Book',
            author='Test Author',
            isbn='1234567890'
        )
    
    def test_create_review(self):
        url = reverse('book-reviews', args=[self.book.id])
        data = {
            'rating': 5,
            'review_text': 'Excellent book!',
            'user': self.user.id,
            'book': self.book.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Review.objects.count(), 1)
        self.assertEqual(Review.objects.first().rating, 5)
    
    def test_duplicate_review(self):
        Review.objects.create(
            user=self.user,
            book=self.book,
            rating=4,
            review_text='Good book'
        )
        
        url = reverse('book-reviews', args=[self.book.id])
        data = {
            'rating': 5,
            'review_text': 'Trying to review again',
            'user': self.user.id,
            'book': self.book.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_get_reviews(self):
        Review.objects.create(
            user=self.user,
            book=self.book,
            rating=4,
            review_text='Good book'
        )
        
        url = reverse('book-reviews', args=[self.book.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)