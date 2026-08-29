import os
import discord
from dotenv import load_dotenv

CATEGORY = "Help"

# Only non-privileged intents. Message Content / Members / Presences
# are not required: we react to a message being sent, never its text.
intents = discord.Intents(guilds=True, guild_messages=True)

client = discord.Client(intents=intents)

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
print(
    f"channel-mover starting discord.py={discord.__version__} "
    f"intents={intents.value} message_content={intents.message_content} "
    f"members={intents.members} presences={intents.presences}",
    flush=True,
)
client.run(os.getenv("TOKEN"))