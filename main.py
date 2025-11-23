import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Получаем токен бота из .env
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в .env файле")

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Задание 1: Простое меню с кнопками
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Обработчик команды /start с кнопками 'Привет' и 'Пока'"""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Привет"), KeyboardButton(text="Пока")]
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите действие (кнопки внизу) или /help:", reply_markup=keyboard)


@dp.message(lambda message: message.text == "Привет")
async def hello_handler(message: types.Message):
    """Обработчик нажатия кнопки 'Привет'"""
    user_name = message.from_user.first_name or "пользователь"
    await message.answer(f"Привет, {user_name}!")


@dp.message(lambda message: message.text == "Пока")
async def goodbye_handler(message: types.Message):
    """Обработчик нажатия кнопки 'Пока'"""
    user_name = message.from_user.first_name or "пользователь"
    await message.answer(f"До свидания, {user_name}!")


# Команда /help
@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    """Обработчик команды /help с информацией о доступных командах"""
    help_text = (
        "📋 <b>Доступные команды:</b>\n\n"
        "/start - Показать меню с кнопками 'Привет' и 'Пока'\n"
        "/links - Показать инлайн-кнопки с URL-ссылками на Яндекс\n"
        "/dynamic - Показать динамическую клавиатуру с опциями\n"
        "/help - Показать это сообщение с описанием команд"
    )
    await message.answer(help_text, parse_mode="HTML")


# Задание 2: Кнопки с URL-ссылками
@dp.message(Command("links"))
async def cmd_links(message: types.Message):
    """Обработчик команды /links с инлайн-кнопками URL"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Яндекс Новости", url="https://dzen.ru/news")],
            [InlineKeyboardButton(text="Яндекс Музыка", url="https://music.yandex.ru/")],
            [InlineKeyboardButton(text="Яндекс Видео", url="https://yandex.ru/video/")]
        ]
    )
    await message.answer("Выберите ссылку:", reply_markup=keyboard)


# Задание 3: Динамическое изменение клавиатуры
@dp.message(Command("dynamic"))
async def cmd_dynamic(message: types.Message):
    """Обработчик команды /dynamic с динамической клавиатурой"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Показать больше", callback_data="show_more")]
        ]
    )
    await message.answer("Нажмите на кнопку:", reply_markup=keyboard)


@dp.callback_query(lambda c: c.data == "show_more")
async def show_more_options(callback: types.CallbackQuery):
    """Обработчик нажатия кнопки 'Показать больше'"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Опция 1", callback_data="option_1")],
            [InlineKeyboardButton(text="Опция 2", callback_data="option_2")]
        ]
    )
    await callback.message.edit_text("Выберите опцию : ", reply_markup=keyboard)
    await callback.answer()


@dp.callback_query(lambda c: c.data in ["option_1", "option_2"])
async def option_handler(callback: types.CallbackQuery):
    """Обработчик нажатия на опции"""
    option_text = "Опция 1" if callback.data == "option_1" else "Опция 2"
    await callback.answer(f"Выбрана {option_text}", show_alert=True)
    await callback.message.answer(f"Вы выбрали: {option_text}")


async def main():
    """Главная функция для запуска бота"""
    print("Бот запущен...")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        print("Бот остановлен. Соединения закрыты.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nБот остановлен пользователем")

