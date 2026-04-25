import discord

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send(f'Hola, soy un bot {client.user}!')
    elif  message.content.startswith('$pelau'):
        if len(message.content) > 4:
            count_heh = int(message.content[4:])
        else:
            count_heh = 5
        await message.channel.send("pelau " * count_heh)
    elif message.content.startswith('$dime un chiste'):
        await message.channel.send('que le dijo un pez a otro pez? nose')
    elif  message.content.startswith('$de que esta hecho el agua oxigenada'):
        await message.channel.send('h2o2')
        
client.run("token")