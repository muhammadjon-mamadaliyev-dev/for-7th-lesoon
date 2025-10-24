from django.contrib import admin
from .models import Book
# Register your models here.
@admin.register(Book)
class AdminBooks(admin.ModelAdmin):
    list_display = ['title','author','published_date']
    