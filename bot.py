import telebot
from deep_translator import GoogleTranslator
from langdetect import detect

bot = telebot.TeleBot("8455094547:AAHzmlXOOerZS0BZoEOVfSrl-zO4BsYSLPM")

@bot.message_handler(func=lambda message: True)
def translate_message(message):
    try:
        if not message.text:
            bot.send_message(message.chat.id, "Пожалуйста, отправьте текст для перевода.")
            return

        src_lang = detect(message.text)

        if src_lang == "ru":
            translated = GoogleTranslator(source='ru', target='en').translate(message.text)
        else:
            translated = GoogleTranslator(source=src_lang, target='ru').translate(message.text)

        bot.send_message(message.chat.id, translated)

    except Exception as e:
        bot.send_message(message.chat.id, f"Ошибка перевода: {str(e)}")

if __name__ == "__main__":
    bot.polling(none_stop=True)
