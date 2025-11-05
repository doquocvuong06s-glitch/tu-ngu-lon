from django.shortcuts import render, get_object_or_404
from .models import Lesson, Word


def lesson_list(request):
    """Hiển thị tất cả các bài học đã được xuất bản."""
    published_lessons = Lesson.objects.filter(is_published=True).order_by('title')
    context = {'lessons': published_lessons}
    return render(request, 'lessons/lesson_list.html', context)


def lesson_detail(request, lesson_id):
    """Hiển thị chi tiết một bài học và các từ vựng liên quan."""
    lesson = get_object_or_404(Lesson, pk=lesson_id)
    # Lấy tất cả từ vựng thuộc bài học này
    words = Word.objects.filter(lesson=lesson)

    context = {
        'lesson': lesson,
        'words': words
    }
    return render(request, 'lessons/lesson_detail.html', context)