from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Khi người dùng truy cập /lessons/, Django sẽ chuyển hướng đến lessons.urls
    path('lessons/', include('lessons.urls')), 
]