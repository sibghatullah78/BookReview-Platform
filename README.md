## Author

👤 **Sibghatullah**  
📧 Email: [sibghatullah94958@gmail.com](mailto:sibghatullah94958@gmail.com)  
# BookReview Platform

A Django REST API for managing books and reviews.

---

## 📌 Schema Design

### Database Models
- **User**: Django's built-in User model (`id`, `username`, `email`, `password`)
- **Book**: `id`, `title`, `author`, `published_date`, `isbn`, `created_at`, `updated_at`
- **Review**: `id`, `user_id`, `book_id`, `rating (1-5)`, `review_text`, `created_at`, `updated_at`

### Constraints
- Unique constraint on (user, book) → prevents duplicate reviews  
- Rating validation (1-5 stars)  
- ISBN validation (minimum 10 characters)

### Database Schema Diagram
📊 The database schema diagram (ERD) has been generated and is available here:  
```
/docs/schema.png
```

---

## 🚀 API Endpoints

### Books
- `GET /api/books/` → List all books (with filtering and search)
- `POST /api/books/` → Create a new book
- `GET /api/books/{id}/` → Get book details
- `GET /api/books/top-rated/` → Get top rated books
- `GET /api/books/active-reviewers/` → Get users with most reviews
- `GET /api/books/most-active-reviewer/` → Get the most active reviewer

### Reviews
- `GET /api/books/{book_id}/reviews/` → Get reviews for a book (paginated)
- `POST /api/books/{book_id}/reviews/` → Create a review for a book

---

## 🛠️ ORM Queries

### Top 3 books with highest average rating
```python
Book.objects.annotate(
    avg_rating=Avg('reviews__rating'),
    review_count=Count('reviews')
).filter(
    review_count__gt=0
).order_by('-avg_rating')[:3]
```

### Users who reviewed more than 5 books
```python
User.objects.annotate(
    review_count=Count('reviews')
).filter(
    review_count__gt=5
).values('username', 'review_count')
```

### Most active reviewer
```python
User.objects.annotate(
    review_count=Count('reviews')
).order_by('-review_count').values('username', 'review_count').first()
```

### Reviews for a book sorted by rating
```python
Review.objects.filter(book_id=book_id)
    .select_related('user')
    .order_by('-rating', '-created_at')
```

---

## ⚙️ Setup Instructions

### Local Development
1. Clone the repository  
2. Create virtual environment:  
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:  
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables (`.env`):
   ```
   DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
   SECRET_KEY, DEBUG
   ```
5. Run migrations:  
   ```bash
   python manage.py migrate
   ```
6. Create superuser:  
   ```bash
   python manage.py createsuperuser
   ```
7. Start server:  
   ```bash
   python manage.py runserver
   ```

API will be available at: [http://localhost:8000](http://localhost:8000)  

📄 API Docs: [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/)  
📜 OpenAPI Schema: [`schema.yml`](./schema.yml)

---

### Docker Deployment
1. Install Docker & Docker Compose  
2. Run:  
   ```bash
   docker-compose up --build
   ```
3. Run migrations:  
   ```bash
   docker-compose exec web python manage.py migrate
   ```
4. Create superuser:  
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

---

## 📡 API Testing with `curl`

### Create a Book
```bash
curl -X POST http://localhost:8000/api/books/   -H "Content-Type: application/json"   -d '{
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "9780743273565"
  }'
```

### Add a Review
```bash
curl -X POST http://localhost:8000/api/books/1/reviews/   -H "Content-Type: application/json"   -d '{
    "rating": 5,
    "review_text": "A classic masterpiece"
  }'
```

### Get All Books
```bash
curl -X GET http://localhost:8000/api/books/
```

### Get Top Rated Books
```bash
curl -X GET http://localhost:8000/api/books/top-rated/
```

### Get Reviews for a Book
```bash
curl -X GET http://localhost:8000/api/books/1/reviews/
```

---

## 🧪 Testing
Run tests locally:  
```bash
python manage.py test
```

