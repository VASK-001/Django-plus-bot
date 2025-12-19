# tg_bot/bot.py
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests
import asyncio
from datetime import datetime
import logging
import sys
import os
from pathlib import Path

# Добавляем папку tg_bot в PYTHONPATH
current_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(current_dir))

# Импортируем настройки
from config import BOT_TOKEN, API_URL

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает команду /start"""
    user = update.effective_user

    # Формируем данные для отправки в наш Django API
    user_data = {
        'telegram_id': user.id,
        'username': user.username,
        'first_name': user.first_name,
        'last_name': user.last_name,
    }

    # Логируем
    logger.info(f"Пользователь {user.id} ({user.username}) нажал /start")

    try:
        # Отправляем POST-запрос в НАШЕ Django API
        response = requests.post(API_URL, json=user_data, timeout=5)

        if response.status_code == 201:
            # Успешная регистрация
            await update.message.reply_html(
                f"✅ Привет, {user.mention_html()}!\n"
                f"Ты успешно зарегистрирован в системе магазина.\n"
                f"Твой ID: {user.id}\n"
                f"Время: {datetime.now().strftime('%H:%M:%S')}"
            )
            logger.info(f"Пользователь {user.id} зарегистрирован в API")
        else:
            # Ошибка API
            await update.message.reply_text(
                f"❌ Ошибка регистрации. Сервер вернул код {response.status_code}\n"
                f"Ответ: {response.text}"
            )
            logger.error(f"API ошибка: {response.status_code} - {response.text}")

    except requests.exceptions.ConnectionError:
        await update.message.reply_text(
            "❌ Не удалось подключиться к серверу.\n"
            "Убедитесь, что Django сервер запущен: python manage.py runserver"
        )
        logger.error("Нет подключения к Django API")
    except Exception as e:
        await update.message.reply_text(f"❌ Неизвестная ошибка: {str(e)}")
        logger.error(f"Ошибка: {str(e)}")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает команду /help"""
    await update.message.reply_text(
        "Доступные команды:\n"
        "/start - регистрация в системе магазина\n"
        "/help - эта справка"
    )


def main() -> None:
    """Запуск бота"""
    # Создаём приложение бота
    app = Application.builder().token(BOT_TOKEN).build()

    # Регистрируем обработчики команд
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    # Запускаем бота
    logger.info("Бот запускается...")
    print("=" * 50)
    print("🤖 Бот Django Shop Bot запускается")
    print(f"🔗 API: {API_URL}")
    print("=" * 50)

    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()