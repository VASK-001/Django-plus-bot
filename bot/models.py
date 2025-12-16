# bot/models.py
from django.db import models

# Каждый класс Model описывает 1 таблицу в БД
class TelegramUser(models.Model):
    """
    Модель (таблица) для хранения данных пользователя Telegram.
    Поля класса = столбцы в таблице.
    """
    # Telegram выдает пользователю уникальный постоянный числовой ID
    telegram_id = models.BigIntegerField(unique=True, verbose_name="ID в Telegram")
    # Username м меняться, а м и отсутствовать. 'null=True, blank=True' это разрешает.
    username = models.CharField(max_length=32, null=True, blank=True, verbose_name="Ник")
    # Имя пользователя (необязательное поле)
    first_name = models.CharField(max_length=64, verbose_name="Имя")
    # Дата и время автоматического создания записи. Заполняется при первом сохранении.
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата регистрации")

    class Meta:
        # ЧЧ имя модели в единственном и множественном числе
        verbose_name = "Пользователь Telegram"
        verbose_name_plural = "Пользователи Telegram"

    def __str__(self):
        # Этот метод опр, как б отображаться запись в админке и shell
        # Если есть username, покажем его, если нет - покажем first_name
        display_name = self.username if self.username else self.first_name
        return f"{display_name} (ID: {self.telegram_id})"
