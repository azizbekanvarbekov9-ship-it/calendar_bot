import calendar

from aiogram.utils.keyboard import InlineKeyboardBuilder


inline_builder = InlineKeyboardBuilder()

kalendar = calendar.Calendar()

kalendar = kalendar.itermonthdays(year=2026, month=1)


def make_calendar_keyboard():
    """
    Kalendarga oid inline klaviatura yaratish funksiyasi.
    """
    for i in ("Du", "Se", "Ch", "Pay", "Ju", "Sha", "Yak"):
        inline_builder.button(text=i, callback_data=i)

    for i in kalendar:
        if i == 0:
            inline_builder.button(text=" ", callback_data=" ")
        else:
            inline_builder.button(text=str(i), callback_data=str(i))

    inline_builder.adjust(7, repeat=True)
    return inline_builder.as_markup()


inline_builder = make_calendar_keyboard()
