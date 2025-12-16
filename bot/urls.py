# bot/urls.py
from django.urls import path
from .views import TelegramUserRegisterView

urlpatterns = [
    # При обращении к адресу 'api/register/' б вызван метод `post` класса TelegramUserRegisterView
    path('api/register/', TelegramUserRegisterView.as_view(), name='register_user'),
]
