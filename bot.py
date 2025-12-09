import telebot
import requests
import json

bot = telebot.TeleBot('8574231640:AAEtyOW-uRHtiDiSEliyhRehJ2IkknJrZMw')
API = 'b249fd40a98a7ebfc820665a500d809c'


@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    bot.send_message(user_id, 'Приветствую тебя. Введи город для отображения погоды')

@bot.message_handler(content_types=['text'])
def get_weather(message):
    user_id = message.from_user.id
    city = message.text.strip().lower()
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric')
    data = json.loads(res.text)
    temp = data['main']['temp']
    bot.reply_to(message, f'Погода сейчас: {temp} градусов')
    image = 'pngtree-sun-logo-as-an-icon-or-symbol-vector-png-image_12236085.png' if temp > 5.0 else '1688031394_kartin-papik-pro-p-kartinki-tuchi-i-solntse-dlya-detei-68.jpg'
    file = open('./' + image, 'rb')
    bot.send_photo(user_id, file)




bot.polling(non_stop=True)
