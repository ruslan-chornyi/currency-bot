from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, WebAppInfo

MENU_URL = "https://ruslan-chornyi.github.io/currency-bot/"


def menu_keyboard(codes: list[str]) -> ReplyKeyboardMarkup:
    url = f"{MENU_URL}?selected={','.join(codes)}"
    button = KeyboardButton(text="Choose currencies", web_app=WebAppInfo(url=url))
    return ReplyKeyboardMarkup(keyboard=[[button]], resize_keyboard=True)