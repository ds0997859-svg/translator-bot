import telebot
from deep_translator import GoogleTranslator
from langdetect import detect
import time

# 🔑 Твой токен
bot = telebot.TeleBot("8455094547:AAHzmlXOOerZS0BZoEOVfSrl-zO4BsYSLPM")

@bot.message_handler(func=lambda message: True)
def translate_message(message):
    try:
        if not message.text:
            bot.send_message(message.chat.id, "Пожалуйста, отправьте текст для перевода.")
            return

        src_lang = detect(message.text)

        # Определяем направление перевода
        if src_lang == "ru":
            translated = GoogleTranslator(source='ru', target='en').translate(message.text)
        else:
            translated = GoogleTranslator(source=src_lang, target='ru').translate(message.text)

        bot.send_message(message.chat.id, translated)

    except Exception as e:
        bot.send_message(message.chat.id, f"⚠️ Ошибка перевода: {str(e)}")

# 🔄 Безопасный запуск polling, чтобы бот не останавливался при обрыве
while True:
    try:
        print("✅ Бот запущен и готов к работе!")
        bot.polling(none_stop=True, timeout=60, long_polling_timeout=60)
    except Exception as e:
        print(f"⚠️ Ошибка соединения: {e}\nПерезапуск через 5 секунд...")
        time.sleep(5)
