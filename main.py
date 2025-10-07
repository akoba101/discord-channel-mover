import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

CATEGORY = "Help"

intents = discord.Intents.default()
intents.guilds = True
intents.guild_messages = True
intents.message_content = True

client = commands.Bot(command_prefix="/", intents=intents)

@client.event
async def on_ready():
    print('ArtooDB2 standing by.')


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    channel = message.channel
    category = channel.category
    
    if not isinstance(channel, discord.TextChannel):
        return
        
    if category is None or category.name != CATEGORY:
        return
    
    print('{} | {} {}\t|\t{}'.format(message.created_at, channel.position, channel.name.ljust(12, ' '), message.author))
    
    bottom = max(c.position for c in category.text_channels)
    if channel.position < bottom:
        await channel.move(end=True)


load_dotenv()
client.run(os.getenv("TOKEN"))