from django.urls import path
from . import views

urlpatterns = [
    path('books/<int:book_id>/reviews/', 
         views.ReviewListCreateView.as_view(), 
         name='book-reviews'),
]