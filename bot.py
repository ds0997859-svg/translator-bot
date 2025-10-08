import telebot
from deep_translator import GoogleTranslator
from langdetect import detect
import time

# 🔑 Твой токен
bot = telebot.TeleBot("8455094547:AAHzmlXOOerZS0BZoEOVfSrl-zO4BsYSLPM")

# 🆔 Твой Telegram ID — сюда бот отправит сообщение при запуске
# Чтобы узнать свой ID, запусти бота @userinfobot в Telegram
ADMIN_ID = 123456789  # замени на свой ID

# 💬 Команда для перевода на любой язык
@bot.message_handler(commands=['to'])
def custom_translate(message):
    try:
        parts = message.text.split(maxsplit=2)
        if len(parts) < 3:
            bot.send_message(message.chat.id, "Используй формат:\n/to [код_языка] [текст]\nНапример:\n/to fr Привет!")
            return

        target_lang = parts[1]
        text_to_translate = parts[2]

        src_lang = detect(text_to_translate)
        translated = GoogleTranslator(source=src_lang, target=target_lang).translate(text_to_translate)

        bot.send_message(message.chat.id, f"🔤 Перевод ({src_lang} → {target_lang}):\n{translated}")

    except Exception as e:
        bot.send_message(message.chat.id, f"⚠️ Ошибка перевода: {str(e)}")

# 💬 Автоматический перевод между русским и английским
@bot.message_handler(func=lambda message: True)
def auto_translate(message):
    try:
        if not message.text:
            bot.send_message(message.chat.id, "Пожалуйста, отправьте текст для перевода.")
            return

        src_lang = detect(message.text)
        if src_lang == "ru":
            target_lang = "en"
        else:
            target_lang = "ru"

        translated = GoogleTranslator(source=src_lang, target=target_lang).translate(message.text)
        bot.send_message(message.chat.id, f"🔤 ({src_lang} → {target_lang}):\n{translated}")

    except Exception as e:
        bot.send_message(message.chat.id, f"⚠️ Ошибка перевода: {str(e)}")

# 🔁 Защита от сбоев — бот не падает, даже если Telegram зависнет
while True:
    try:
        print("✅ Бот запущен и готов к работе!")
        try:
            # 💌 Отправляем сообщение админу при старте
            bot.send_message(ADMIN_ID, "✅ Бот запущен и работает!")
        except Exception:
            print("⚠️ Не удалось отправить сообщение админу. Возможно, ID неверный.")
        bot.polling(none_stop=True, timeout=60, long_polling_timeout=60)
    except Exception as e:
        print(f"⚠️ Ошибка соединения: {e}\nПерезапуск через 5 секунд...")
        time.sleep(5)
