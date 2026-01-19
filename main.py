from telebot import TeleBot
import asyncio
import aiohttp

TOKEN = "8306302807:AAFm2u4iZ_Z0mwpxXWSB5YiuhfnStrV_JPc"
API = "b01e7608c07f15c54ff9d9b64d478705"

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "shahar kirit")

@bot.message_handler(func=lambda x: True)
def get_weather(message):
    asyncio.run(weather(message))

async def weather(message):
    city = message.text
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status != 200:
                bot.send_message(message.chat.id, "shahar yoq")
                return

            data = await response.json()
            temp = data['main']['temp']
            bot.send_message(
                message.chat.id,
                f" {city} harorati: {temp}"
            )

if __name__ == "__main__":
    print("Bot ishladi")
    bot.infinity_polling()