from django.contrib import admin
from .models import Profile, Book, BookRequest
admin.site.register(Profile)
admin.site.register(Book)
admin.site.register(BookRequest)
