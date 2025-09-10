import os
from twitchio.ext import commands

# Создаём Twitch-бота
bot = commands.Bot(
    token=os.getenv("qgdhhqgtc2w9snphx33zj2947o2h5c"),
    prefix="!",
    initial_channels=[os.getenv("o_LILIT_o")]
)

@bot.event
async def event_ready():
    print(f"🤖 Бот {bot.nick} подключился и готов работать!")

@bot.command()
async def hello(ctx):
    await ctx.send(f"Привет, {ctx.author.name}!")

bot.run()
