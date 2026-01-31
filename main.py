"""
Ushbu fayl botning asosiy ishga tushirish nuqtasidir.
Bu yerda bot sozlanadi, xabar va callback so'rovlarini qayta ishlash ro'yxatga olinadi
"""
from asyncio import run

from aiogram import Bot, Dispatcher, F

import functions
import callback_functions


dp = Dispatcher()


async def startup_answer(bot: Bot):
    """
    Ushbu funksiya bot ishga tushganda chaqiriladi.
    """
    await bot.send_message(2132289405, "Bot ishga tushdi👌")


async def shutdown_answer(bot: Bot):
    """
    Ushbu funksiya bot to'xtatilganda chaqiriladi.
    """
    await bot.send_message(2132289405, "Bot ishdan to'xtadi")


async def start():
    """
    Ushbu funksiya botni ishga tushiradi va barcha ro'yxatga olishlarni amalga oshiradi.
    """
    dp.startup.register(startup_answer)
    dp.shutdown.register(shutdown_answer)

    # handle callback button
    dp.callback_query.register(callback_functions.handle_day, lambda c: c.data.isdigit())

    # handle start command and echo
    dp.message.register(functions.send_welcome, F.text == "/start")
    dp.message.register(functions.echo)

    bot = Bot("6143382079:AAF4CHF8nu1fhWxr5ej6KY1UZfNebePd7Dk")
    await dp.start_polling(bot, polling_timeout=1)


run(start())
