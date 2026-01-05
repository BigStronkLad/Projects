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

#randInt
def randImg():
    maxNumb = 0
    print("Start\n")
    with open("discord\imageLinks.txt", "r") as imageFile:
        for count, line in enumerate(imageFile):
            pass
        maxNumb = count + 1
        print(f'Phase 1: Number of Lines: {maxNumb}\n')
        randNumb = random.randint(0, maxNumb-1)
        print(f'Phase 2: Random Number: {randNumb}\n')
    with open("discord\imageLinks.txt", "r") as imageLine:
        fileLine = imageLine.readlines()[randNumb]
        print(f'Phase 3: File: {fileLine}\n')
    return fileLine

#Cat Commands
@bot.tree.command(name='cats', description='Sends an image of a cat')
async def catReaction(interaction: discord.Interaction):
    await interaction.channel.send(file=discord.File(randImg().strip("\n")))

@bot.command(name='eepy')
async def catSleep(ctx):
    await ctx.channel.send(file=discord.File("discord\images\eepy\\" + random.choice(os.listdir("discord\images\eepy"))))

@bot.command(name='angy')
async def catAngy(ctx):
    await ctx.channel.send(file=discord.File("discord\images\\angy\\" + random.choice(os.listdir("discord\images\\angy"))))

@bot.command(name='sad')
async def catSad(ctx):
    await ctx.channel.send(file=discord.File("discord\images\sad\\" + random.choice(os.listdir("discord\images\sad"))))

@bot.command(name='funni')
async def catFunni(ctx):
    await ctx.channel.send(file=discord.File("discord\images\\funni\\" + random.choice(os.listdir("discord\images\\funni"))))



#Dice command
@bot.tree.command(name='dice', description='roll dice')
async def dice(interaction:discord.Interaction, roll: str):
    await interaction.response.send_message(dice_autocompletion(roll))


def dice_autocompletion(args):
    status = False
    sign = ""
    newArgs = args

    if "+" in args:
        newArgs = args.split("+")
        sign = "+"
    elif "-" in args:
        newArgs = args.split("-")
        sign = "-"

    for s in range(21):
        if "d" + str(s) in args:
            status = True

    if type(newArgs) is not list and int(newArgs.strip("d")) > 20:
        return "WRONG! :index_pointing_at_the_viewer:. Please use a d1 up to d20"
        status = False
    elif type(newArgs) is list and int(newArgs[0].strip("d")) > 20: 
        return "WRONG! :index_pointing_at_the_viewer:. Please use a d1 up to d20"
        status = False

    if int(newArgs[1]) > 50 or int(newArgs[1]) < -10:
        return "WRONG! :index_pointing_at_the_viewer:. Please use a modifier between '-10'->'50'"
        status = False
    
    if status:
        if type(newArgs) is not list:
            roll = newArgs.strip("d")
            rollNumber = random.randint(1, int(roll))
        else:
            roll = newArgs[0].strip("d")
            rollNumber = random.randint(1, int(roll))

        rollResult = rollNumber

        if sign == "+":
            rollResult += int(newArgs[1])
        elif sign == "-":
            rollResult -= int(newArgs[1])
            if rollResult < 1:
                rollResult = 1
        
        return "Dice (+/- modifier): " + str(args) + ". Roll: " + str(rollNumber) + ". Result: " + str(rollResult)
    

@bot.event
async def on_ready():
    guild = discord.utils.find(lambda g: g.name == GUILD, bot.guilds)
    print(f'{bot.user} is running on the following Guild: {guild.name}')

    members = "\n - ".join([member.name for member in guild.members])
    print(f'Guild members:\n - {members}')

    await bot.tree.sync()
bot.run(TOKEN)