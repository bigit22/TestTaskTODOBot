from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def categories_kb(categories: list[tuple[int | None, str]]) -> InlineKeyboardMarkup:
    buttons = [[InlineKeyboardButton(text=name, callback_data=f"cat:{cid if cid else 0}")] for cid, name in categories]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def tasks_kb(tasks: list[tuple[int, str]]) -> InlineKeyboardMarkup:
    rows = [[InlineKeyboardButton(text=f"✅ {title}", callback_data=f"done:{tid}")] for tid, title in tasks]
    return InlineKeyboardMarkup(inline_keyboard=rows)
