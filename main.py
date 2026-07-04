from telebot import TeleBot
from telebot.types import Message
from datetime import datetime

bot = TeleBot('8803433177:AAErmrkAkfhrvDzNi1N7Q57ZzJQpCeHDG5Q')

GROUP_CHAT_ID = -1002890414243

@bot.message_handler(commands=['start'])
def start(message: Message):
    bot.send_message(message.chat.id, "Salom. Botimizga xush kelibsiz!")

@bot.message_handler(commands=['help'])
def help(message: Message):
    bot.send_message(message.chat.id, "Sizga qanday yordam bera olishim mumkin?")

@bot.message_handler(commands=['info'])
def info(message: Message):
    bot.send_message(message.chat.id, "Bu bot hozircha nima yozsez shuni qaytarib yozib beradi.")

@bot.message_handler(commands=['time'])
def time(message: Message):
    bot.send_message(message.chat.id, f"Hozirgi vaqt: {datetime.now().strftime('%H:%M:%S')}")

@bot.message_handler(commands=['echo'])
def echo(message: Message):
    text = message.text.replace('/echo', '').strip()
    if text:
        bot.send_message(message.chat.id, f"Echo: {text}")
    else:
        bot.send_message(message.chat.id, "Biror matn yozing masalan /echo salom")

@bot.message_handler(commands=['chattype'])
def chat_type(message: Message):
    chat_type = message.chat.type
    if chat_type == 'private':
        bot.send_message(message.chat.id, "Bu shaxsiy chat")
    elif chat_type in ['group', 'supergroup']:
        bot.send_message(message.chat.id, "Bu guruh chat")

@bot.message_handler(commands=['id'])
def group_id(message: Message):
    bot.send_message(message.chat.id, f"Chat ID: {message.chat.id}")

@bot.message_handler(content_types=['text', 'photo', 'video', 'voice', 'document', 'sticker', 'audio', 'contact', 'animation'])
def forward_to_group(message: Message):
    if message.chat.type == 'private':
        bot.copy_message(GROUP_CHAT_ID, message.chat.id, message.message_id)

bot.infinity_polling()