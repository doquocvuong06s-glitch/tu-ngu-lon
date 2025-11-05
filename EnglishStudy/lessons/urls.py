from django.urls import path
from . import views

urlpatterns = [
    # URL: /lessons/
    path('', views.lesson_list, name='lesson_list'),

    # URL: /lessons/1/ (lesson_id=1)
    path('<int:lesson_id>/', views.lesson_detail, name='lesson_detail'),
]