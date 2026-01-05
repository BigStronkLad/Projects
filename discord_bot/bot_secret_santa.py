#!/usr/bin/env python3

import os
import discord
from discord import app_commands
from dotenv import load_dotenv
import random
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv('TOKEN')
GUILD = os.getenv('GUILD')

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)


# Secret Santa command
@bot.tree.command(name='secret_santa', description='Tells everyone who they have for secret santa')
async def secretSanta(interaction:discord.Interaction):
    secret_santa_dict = secretSanta()
    write_santa_list(secret_santa_dict)

    if secret_santa_dict != None:
        for k in secret_santa_dict:
            userName = k.split("/")
            user = await bot.fetch_user(int(userName[1]))
            await user.send("You have: " + secret_santa_dict.get(k))
            print(f'Message sent to: {secret_santa_dict.get(k)}, with User ID: {int(userName[1])}\n')
        print(f'Done')
        await interaction.response.send_message("The deed is done :pensive:")
    else:
        await interaction.response.send_message("Try again")




def secretSanta():
    # Dict in the form of 'Name/UserID': None,
    dict = {
                'User1/1111111111111111': None,
                'User2/2222222222222222': None,
            }
    # List of people participating
    list = ['User1', 'User2']

    while len(list) != 0:
        for i in dict.keys():
            while dict[i] == None:
                name = list.pop(random.randint(0, len(list)-1))
                if name not in i:
                    dict[i] = name
                else:
                    list.append(name)
    return dict

# Write to file / In case someone forgets who they have
def write_santa_list(dict):
    file = open("bot_secret_santa_list.csv", "w")
    secret_santa_list_string = ""
    for k in dict:
        secret_santa_list_string += f'{k}: {dict[k]}\n' 
    file.write(secret_santa_list_string)
    file.close()



@bot.event
async def on_ready():
    guild = discord.utils.find(lambda g: g.name == GUILD, bot.guilds)
    print(f'{bot.user} is running on the following Guild: {guild.name}')

    members = "\n - ".join([member.name for member in guild.members])
    print(f'Guild members:\n - {members}')

    await bot.tree.sync()
bot.run(TOKEN)