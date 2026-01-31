from aiogram.types import Message

import keyboards


async def echo(message: Message):
    """"
    Ushbu funksiya foydalanuvchidan kelgan xabarni takrorlaydi.
    """
    await message.copy_to(message.chat.id)


async def send_welcome(message: Message):
    """ 
    Ushbu funksiya /start buyrug'i kelganda chaqiriladi.
    """
    await message.answer("Xush kelibsiz! Botga xush kelibsiz!", reply_markup=keyboards.inline_builder)
