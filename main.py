import telebot
from telebot.util import extract_arguments
from random import choice
import random
import requests

TOKEN = '8455680204:AAHmhl1Syd8dv_dXFCcaTZRd6U7tG-MpMf8'
WEATHER_API_KEY = 'ВАШ_API_KEY_OPENWEATHERMAP'
bot = telebot.TeleBot(TOKEN)

jokes = [
    "Почему программисты любят темноту? Потому что в темноте меньше багов!",
    "Почему компьютер холодный? Потому что он работает с Windows!",
    "Как программист чихает? «Ач!» (ACH!)"
]

quotes = [
    "Будь изменением, которое хочешь видеть в мире.",
    "Не останавливайся, когда устал, останавливайся, когда закончил.",
    "Успех — это сумма небольших усилий, повторяемых день за днем."
]

facts = [
    "В космосе нет звука.",
    "Осьминоги имеют три сердца.",
    "Мёд никогда не портится."
]

class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand
    
    def info(self):
        return f"Машина: {self.brand}, Цвет: {self.color}"

@bot.message_handler(commands=['joke'])
def send_joke(message):
    bot.reply_to(message, random.choice(jokes))

@bot.message_handler(commands=['quote'])
def send_quote(message):
    bot.reply_to(message, random.choice(quotes))

@bot.message_handler(commands=['fact'])
def send_fact(message):
    bot.reply_to(message, random.choice(facts))

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    bot.reply_to(message, choice(["ОРЕЛ", "РЕШКА"]))

@bot.message_handler(commands=['car'])
def handle_car(message):
    args = extract_arguments(message.text).split()
    if len(args) < 2:
        bot.reply_to(message, "Пожалуйста, укажите цвет и марку машины. Например: /car красный Toyota")
        return
    color = args[0]
    brand = args[1]
    car = Car(color, brand)
    bot.reply_to(message, car.info())

@bot.message_handler(commands=['weather'])
def get_weather(message):
    args = extract_arguments(message.text).split()
    if len(args) < 1:
        bot.reply_to(message, "Укажите город. Например: /weather Москва")
        return
    city = args[0]
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ru"
    response = requests.get(url).json()
    if response.get("cod") != 200:
        bot.reply_to(message, "Город не найден")
        return
    temp = response['main']['temp']
    description = response['weather'][0]['description']
    bot.reply_to(message, f"Погода в {city}: {temp}°C, {description}")

bot.polling()
