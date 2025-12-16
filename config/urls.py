# config/urls.py
from django.contrib import admin
from django.urls import path, include  # Импортируем функцию include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Подключаем все URL-адреса из приложения 'bot'.
    # Префикс 'api/' будет общим для всех адресов этого приложения.
    path('', include('bot.urls')),
]
