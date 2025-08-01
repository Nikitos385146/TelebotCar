import telebot
from config import TOKEN
from ai_logic import get_class

# Замени 'TOKEN' на токен твоего бота
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот для определения марок автомобилей (Omoda и Jaecoo) и их примерной цены"  )


@bot.message_handler(commands=['whoareyou'])
def send_whoareyou(message):
    bot.reply_to(message, "Я бот Духа Севера!")



@bot.message_handler(content_types=['photo'])
def get_class_on_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open('images/'+file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    bot.send_message(message.chat.id, "Смотрю на капот...")
    class_name, score = get_class('images/'+file_name)
    if class_name == "Omoda" and score >= 0.9:
        bot.send_message(message.chat.id, "Это Omoda, стоит примерно 2500000 - 3500000")
    elif class_name == "Jaecoo"and score >= 0.9:
        bot.send_message(message.chat.id, "Это Jaecoo, стоит примерно 2500000 - 3000000 рублей.")
    else:
        bot.send_message(message.chat.id, "Рассмотрел капот - не увидел марки:(")


# Запускаем бота
bot.polling()