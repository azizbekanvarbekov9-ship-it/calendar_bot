from aiogram.types import CallbackQuery


async def handle_null(callback: CallbackQuery):
    """
    Ushbu funksiya bo'sh tugma bosilganda chaqiriladi.
    """
    await callback.answer("Empty button")


async def handle_day(callback: CallbackQuery):
    """
    Ushbu funksiya kalendardagi kun tugmasi bosilganda chaqiriladi.
    """
    day = callback.data
    await callback.answer(f"Siz {day}-kunni tanladingiz!")
