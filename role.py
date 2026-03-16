from typing import Union
from functools import wraps
from telebot.types import Message


class UserRole:
    USER = "user"
    ADMIN = "admin"


admin_ids = set()


def set_admins(ids: list[int]):
    global admin_ids
    admin_ids = set(ids)


def get_user_role(user_id: int) -> str:
    if user_id in admin_ids:
        return UserRole.ADMIN
    return UserRole.USER


def is_admin(user_id: int) -> bool:
    return user_id in admin_ids


def admin_only(bot):
    def decorator(func):
        @wraps(func)
        def wrapper(message: Message, *args, **kwargs):
            if not is_admin(message.from_user.id):
                bot.reply_to(message, "⛔ Доступ запрещён.")
                return
            return func(message, *args, **kwargs)

        return wrapper

    return decorator
