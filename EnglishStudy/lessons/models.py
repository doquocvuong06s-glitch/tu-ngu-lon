from django.db import models


# 1. MODEL: Category (Chủ đề lớn)
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Tên Chủ Đề")

    class Meta:
        verbose_name_plural = "Các Chủ Đề"

    def __str__(self):
        return self.name


# 2. MODEL: Lesson (Bài học cụ thể)
class Lesson(models.Model):
    # Khóa ngoại: Liên kết Bài học với một Chủ đề (Category)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='lessons', verbose_name="Chủ Đề")

    title = models.CharField(max_length=200, verbose_name="Tiêu Đề Bài Học")
    description = models.TextField(verbose_name="Mô Tả Chi Tiết")

    # Trường để kiểm soát việc xuất bản
    is_published = models.BooleanField(default=False, verbose_name="Đã Xuất Bản")

    # Trường tự động lưu thời điểm tạo và cập nhật
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Bài Học"
        verbose_name_plural = "Các Bài Học"
        ordering = ['title']

    def __str__(self):
        return self.title


# 3. MODEL: Word (Từ vựng)
class Word(models.Model):
    # Khóa ngoại: Liên kết Từ vựng với một Bài học (Lesson)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='words', verbose_name="Bài Học")

    english_word = models.CharField(max_length=100, verbose_name="Từ Tiếng Anh")
    vietnamese_meaning = models.CharField(max_length=200, verbose_name="Nghĩa Tiếng Việt")
    example_sentence = models.TextField(blank=True, null=True, verbose_name="Câu Ví Dụ")

    def __str__(self):
        return f"{self.english_word} ({self.lesson.title})"

    class Meta:
        verbose_name = "Từ Vựng"
        verbose_name_plural = "Từ Vựng"
        unique_together = ('lesson', 'english_word')  # Không cho phép trùng từ trong cùng 1 bài học