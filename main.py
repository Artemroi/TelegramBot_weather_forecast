import telebot
import requests
import json


bot = telebot.TeleBot('8938445493:AAFZYGY1lV8QR7mfqDSSxFbXaw7KLnOr6Rg')
API = '033e675f6d5f9c7563f3a2df1815c017'

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Введите название города: ")


@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip().lower()
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric')
    if res.status_code == 200:
        data = res.json()
        temp = data['main']['temp']
        cloud_cover = data['weather'][0]['main']
        wind_speed = data['wind']['speed']
        humidity = data['main']['humidity']
        bot.reply_to(message, f'Сейчас температура: {temp} ℃\nОблачность: {cloud_cover}\nСкорость ветра: {wind_speed} м/с\nВлажность: {humidity} %')

        if cloud_cover == 'Clear':
            image = 'sunny.png'
        if cloud_cover == 'Clouds':
            image = 'clouds.png'
        if cloud_cover == 'Scattered clouds':
            image = 'party_cloudy.png'
        if cloud_cover == 'Rain':
            image = 'rain.png'

        file = open('./' + image, 'rb')
        bot.send_photo(message.chat.id, file)
    else:
        bot.reply_to(message, f'Неверно указан город')


bot.polling(non_stop=True)
