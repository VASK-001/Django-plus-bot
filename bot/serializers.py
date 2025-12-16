# bot/serializers.py
from rest_framework import serializers
from .models import TelegramUser

class TelegramUserSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели TelegramUser.
    Определяет, КАКИЕ поля модели б конвертировать в JSON
    и обратно, + КАК их проверять (валидировать).
    """
    class Meta:
        model = TelegramUser  # Указываем, с какой моделью работаем
        fields = ['telegram_id', 'username', 'first_name', 'created_at']  # Поля для API
        # Поле 'id' Django добавит автоматически, 'created_at' тоже auto, но покажем в ответе
        read_only_fields = ['created_at']  # Это поле только для чтения, его нельзя задать через API

    # М ++ доп валидацию. Напр, проверим telegram_id.
    def validate_telegram_id(self, value):
        """Проверяем, что telegram_id >0."""
        if value <= 0:
            raise serializers.ValidationError("telegram_id д б положительным числом.")
        return value
