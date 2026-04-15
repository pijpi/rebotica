import random
import telebot
import config

TOKEN = config.TOKEN
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start_bot(message):
    bot.send_message(message.chat.id, "Угадывай числа которые я буду загадывать (1-10)")
    bot.register_next_step_handler(message, user_message)

def user_message(message):
    bot_number = random.randint(1, 10)
    user_number = int(message.text)
    if user_number == bot_number:
        bot.send_message(message.chat.id, "Поздравляю! Ты угадал число")
    else:
        bot.send_message(message.chat.id, "Попробуй снова")
        bot.register_next_step_handler(message, user_message)


bot.infinity_polling()