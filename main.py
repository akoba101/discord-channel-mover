import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

CATEGORY = "Help"

# Default intents include guilds + guild_messages (not privileged).
# Message Content is privileged and is not needed: we only react to
# the fact that a message was sent, never its text.
intents = discord.Intents.default()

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
token = (os.getenv("TOKEN") or "").strip().strip('"').strip("'")
if not token:
    raise SystemExit(
        "TOKEN is missing or empty. Set TOKEN in .env or the container environment."
    )

try:
    client.run(token)
except discord.LoginFailure:
    raise SystemExit(
        "Discord rejected the bot token. Reset it under the application's "
        "Bot tab and update TOKEN with no quotes or spaces."
    ) from None