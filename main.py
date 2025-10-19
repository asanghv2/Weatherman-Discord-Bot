import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
from weather import Weather

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
weather_api_key = os.getenv('WEATHER_API_KEY')

#Give weather information 

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"Hello, I am {bot.user.name}, my goal is to provide you with the weather information in order to make your life easier!")

@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server {member.name}")


@bot.event
async def on_message(message): 
    if message.author == bot.user:
        return

    if "shit" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention} - don't use that word!")

    await bot.process_commands(message)

@bot.command()
async def weather(ctx, *, message:str):
    try:
        if(message.strip() == "" or not message):
            await ctx.send("You must only enter a valid location after calling this command. Please try again! ")
            return
        else:
            newWeather = Weather(message)
            await ctx.send(f"{newWeather.getCurrentLocation()}")
            await ctx.send(f"{newWeather.getCurrentClimate()}")
    except:
        await ctx.send("You must only enter a valid location after calling this command. Please try again! ")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)