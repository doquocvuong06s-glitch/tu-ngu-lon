from django.contrib import admin
from .models import Category, Lesson, Word # Import 3 Model cần đăng ký

# Đăng ký các Model
admin.site.register(Category)
admin.site.register(Lesson)
admin.site.register(Word)