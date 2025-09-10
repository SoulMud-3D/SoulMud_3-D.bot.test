import telebot
import time
from telebot import types
import requests

TOKEN = "7924576477:AAFU0pAMQ7qLRjZ1Ecw-SL4pdwzlSSYqONg"
bot = telebot.TeleBot(TOKEN)

# --- отключаем вебхук при старте (чтобы не было 409 Conflict)
requests.get(f"https://api.telegram.org/bot{TOKEN}/deleteWebhook")


@bot.message_handler(commands=["start"])
def main(message):
    markup = types.InlineKeyboardMarkup()
    web_app = types.WebAppInfo("https://test-soul-mud-2-0.vercel.app")
    btn = types.InlineKeyboardButton(text="Открыть SoulMud 3-D", web_app=web_app)
    markup.add(btn)
    bot.send_message(
        message.chat.id,
        f"Приветствую, {message.from_user.first_name}! "
        f"Я Бот SoulMud, чтобы зайти в магазин 3-D моделей - нажмите на кнопку SoulMud 3-D",
        reply_markup=markup
    )


@bot.message_handler(commands=["help"])
def main(help):
    bot.send_message(
        help.chat.id,
        "Нужна помощь?\nВот список команд, которые мне доступны:\n"
        "/start - Стартовая команда\n/help - все команды бота\n/info - Подробная информация о нас\n"
    )


@bot.message_handler(commands=["info"])
def main(info):
    bot.send_message(
        info.chat.id,
        "SoulMud - Компания производящая 3-D модели.\n"
        "Валюта покупок - телеграм звезды.\n"
        "Модели производятся из PLA пластика.\n\n"
        "Также мы интересуемся coding-ом и IT в целом.\n"
        "Если вы хотите научиться создавать Telegram-ботов и web_app — "
        "наш бот @SoulMud_code_bot предлагает курс обучения! 🚀"
    )


@bot.message_handler(commands=["shop"])
def main(shop):
    markup = types.InlineKeyboardMarkup()
    web_app = types.WebAppInfo("https://test-soul-mud-2-0.vercel.app")
    btn = types.InlineKeyboardButton(text="🛒 Открыть магазин", web_app=web_app)
    markup.add(btn)
    bot.send_message(shop.chat.id, "Чтобы открыть магазин нажмите кнопку ниже:", reply_markup=markup)

@bot.message_handler(commands=["soulearn"])
def main(soulearn):
    bot.send_message(soulearn.chat.id,"Бот с курсом по изучению программирования сфере телеграм находится в разработке...")

@bot.message_handler(commands=["personal"])
def main(personal):
    bot.send_message(personal.chat.id,"Команда находится в разработке...")


@bot.message_handler()
def info(message):
    if message.text.lower() in [
        "привет", "здарова", "здаров", "пирвет", "пр", "прив",
        "добрый день", "доброго времени суток", "доброе утро", "добрый вечер",
        "хей", "хеллоу", "хай", "хелоу", "ку", "hallo", "hello", "helo", "hi", "hey", "privet", "zdarov"
    ]:
        bot.send_message(
            message.chat.id,
            f"Приветствую, {message.from_user.first_name}! "
            f"Я Бот SoulMud, чтобы зайти в магазин 3-D моделей - нажмите на кнопку SoulMud 3-D"
        )
    elif message.text.lower() in [
        "help", "hepl", "what this bot can do?", "help me", "tutorial", "guide",
        "хелп", "помощь", "помоги", "объясни", "туториал", "гайд", "тутор",
        "команды бота", "возможности бота", "bot commands", "bot help"
    ]:
        bot.send_message(
            message.chat.id,
            "Нужна помощь?\nВот список команд, которые мне доступны:\n"
            "/start - Стартовая команда\n/help - все команды бота\n/info - Подробная информация о нас\n"
        )


while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=60)  # timeout можно увеличить
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        time.sleep(15)