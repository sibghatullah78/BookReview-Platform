from django.urls import path
from . import views

urlpatterns = [
    path('', views.BookListCreateView.as_view(), name='book-list'),
    path('<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
    path('top-rated/', views.top_rated_books, name='top-rated-books'),
    path('active-reviewers/', views.active_reviewers, name='active-reviewers'),
    path('most-active-reviewer/', views.most_active_reviewer, name='most-active-reviewer'),
]