# bot/views.py
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import TelegramUser
from .serializers import TelegramUserSerializer

class TelegramUserRegisterView(APIView):
    """
    API View для регистрации пользователей Telegram.
    Обрабатывает POST-запросы.
    """

    def post(self, request, *args, **kwargs):
        """
        Логика обработки POST-запроса.
        1. Берем данные из запроса (request.data).
        2. >> их сериализатору на проверку и конвертацию.
        3. Если данные верны - сохраняем пользователя в БД.
        4. Возвращаем JSON-ответ с данными нового пользователя или с ошибками.
        """
        # 1 & 2: Создаем экземпляр сериализатора с данными из запроса
        serializer = TelegramUserSerializer(data=request.data)

        # 3: Проверяем данные. is_valid() вызовет все валидаторы, включая наш validate_telegram_id
        if serializer.is_valid():
            # Если данные валидны, сохраняем нового пользователя в БД
            serializer.save()
            # 4: Возвращаем успешный ответ (код 201 Created) с данными нового пользователя
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        # 4 (альтернативный сценарий): Если данные не прошли проверку,
        # возвращаем ошибку (код 400 Bad Request) и список ошибок валидации.
        # Это ОЧЕНЬ полезно при отладке.
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
