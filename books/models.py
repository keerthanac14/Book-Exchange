from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
import re

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="avatars/", blank=True, null=True)
    def __str__(self): return f"{self.user.username}'s profile"

class Book(models.Model):
    STATUS_CHOICES = [("Available","Available"),("Reserved","Reserved"),("Borrowed","Borrowed")]
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    isbn = models.CharField(max_length=13, unique=True)
    edition = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    copies = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Available")
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="book_listings")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.title} by {self.author}"

class BookRequest(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="requests")
    requested_by = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Request for {self.book.title} by {self.requested_by.username}"
