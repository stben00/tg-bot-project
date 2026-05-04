import telebot
from dotenv import load_dotenv
import os


load_dotenv()
token = os.getenv("TOKEN")

bot = telebot.TeleBot(token)

user_state = {}

@bot.message_handler(commands=["start"])

def start(message):
    bot.send_message(message.chat.id,"Как тебя зовут ? ")
    user_state[message.chat.id] = {"step": "name"}


@bot.message_handler(content_types=["text"])
def handle(message):
    chat_id = message.chat.id
    state = user_state[chat_id]

    if not state:
        return

    if state["step"] == "name":
        state["name"] = message.text
        state['step'] = "age"
        bot.send_message(chat_id,"Какой у тебя возраст ? ")


if __name__ == "__main__":
    bot.polling(none_stop=True)