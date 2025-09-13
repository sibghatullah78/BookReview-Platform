from django.db import models
from django.core.validators import MinLengthValidator
from django.utils import timezone


class Book(models.Model):
    title = models.CharField(max_length=200, db_index=True)
    author = models.CharField(max_length=100, db_index=True)
    published_date = models.DateField(null=True, blank=True)
    isbn = models.CharField(
        max_length=13, 
        unique=True, 
        validators=[MinLengthValidator(10)],
        help_text="International Standard Book Number"
    )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['author', 'published_date']),
        ]

    def __str__(self):
        return f"{self.title} by {self.author}"