# tg_bot/config.py
import os
from dotenv import load_dotenv
from pathlib import Path

# Ключевое исправление: загружаем .env из корня проекта
BASE_DIR = Path(__file__).resolve().parent.parent  # поднимаемся на 2 уровня
load_dotenv(BASE_DIR / '.env')

# Настройки
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
# Исправляем API_URL - ваш Django на 8000 порту
API_URL = 'http://127.0.0.1:8000/api/register/'

if not BOT_TOKEN:
    raise ValueError("❌ Токен бота не найден! Проверьте .env файл")

print(f"✅ Конфиг загружен. API: {API_URL}")