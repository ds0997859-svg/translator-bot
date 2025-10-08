import telebot
from telebot import types
from deep_translator import GoogleTranslator
from langdetect import detect
import time

# 🔑 Токен твоего бота
bot = telebot.TeleBot("8455094547:AAHzmlXOOerZS0BZoEOVfSrl-zO4BsYSLPM")

# 🆔 Твой Telegram ID (бот будет писать тебе при запуске)
ADMIN_ID = 7082865658

# 🌍 Список языков и их флаги
LANGUAGES = {
    "en": "🇬🇧 Английский",
    "fr": "🇫🇷 Французский",
    "de": "🇩🇪 Немецкий",
    "es": "🇪🇸 Испанский",
    "it": "🇮🇹 Итальянский",
    "uk": "🇺🇦 Українська",
    "pl": "🇵🇱 Польский",
    "tr": "🇹🇷 Турецкий",
    "ja": "🇯🇵 Японский",
    "ko": "🇰🇷 Корейский",
    "zh-CN": "🇨🇳 Китайский",
}

# 🆘 Команда /help
@bot.message_handler(commands=['help', 'start'])
def help_command(message):
    text = (
        "👋 Привет! Я — бот-переводчик 🌍\n\n"
        "📖 *Вот что я умею:*\n"
        "1️⃣ Просто напиши сообщение — появятся кнопки языков.\n"
        "2️⃣ Нажми на нужный язык, и я переведу твой текст ✨\n\n"
        "🧠 Поддерживаются десятки языков (английский, французский, немецкий, испанский и др.)"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

# 🗣️ Когда пользователь отправляет текст
@bot.message_handler(func=lambda message: True)
def ask_language(message):
    if not message.text:
        bot.send_message(message.chat.id, "Пожалуйста, отправьте текст для перевода.")
        return

    src_lang = detect(message.text)

    # Сохраняем текст пользователя и показываем кнопки языков
    bot.send_message(message.chat.id, f"🌐 Определён язык: {src_lang}\nВыберите язык для перевода ↓")

    markup = types.InlineKeyboardMarkup(row_width=3)
    buttons = [types.InlineKeyboardButton(text=v, callback_data=f"{k}|{message.text}") for k, v in LANGUAGES.items()]
    markup.add(*buttons)

    bot.send_message(message.chat.id, "На какой язык перевести?", reply_markup=markup)

# 🔘 Обработка нажатий кнопок
@bot.callback_query_handler(func=lambda call: True)
def handle_language_choice(call):
    try:
        lang_code, text_to_translate = call.data.split("|", 1)
        src_lang = detect(text_to_translate)

        translated = GoogleTranslator(source=src_lang, target=lang_code).translate(text_to_translate)

        bot.send_message(
            call.message.chat.id,
            f"🔤 Перевод ({src_lang} → {lang_code}):\n{translated}"
        )
    except Exception as e:
        bot.send_message(call.message.chat.id, f"⚠️ Ошибка перевода: {str(e)}")

# 🔁 Перезапуск при сбоях
while True:
    try:
        print("✅ Бот запущен и готов к работе!")
        try:
            bot.send_message(ADMIN_ID, "✅ Бот успешно запущен и готов к работе!")
        except Exception:
            print("⚠️ Не удалось отправить сообщение админу.")
        bot.polling(none_stop=True, timeout=60, long_polling_timeout=60)
    except Exception as e:
        print(f"⚠️ Ошибка соединения: {e}\nПерезапуск через 5 секунд...")
        time.sleep(5)
