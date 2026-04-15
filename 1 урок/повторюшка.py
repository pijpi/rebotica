import telebot
import config


TOKEN = config.TOKEN
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start_bot(message):
    bot.send_message(message.chat.id, "Я буду повторять твои сообщения, попробуй что-нибудь написать.")
    bot.register_next_step_handler(message, user_message)

def user_message(message):
    text = message.text
    bot.send_message(message.chat.id, text)
    bot.register_next_step_handler(message, user_message)

bot.infinity_polling()