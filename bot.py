import discord
import random
import os
from discord.ext import commands

# ---------- INTENTS ----------
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ---------- COIN SYSTEM ----------
coins = {}

def get_coins(user_id):
    return coins.get(user_id, 1000)

def spend_coins(user_id, amount):
    if get_coins(user_id) >= amount:
        coins[user_id] = get_coins(user_id) - amount
        return True
    return False

def add_coins(user_id, amount):
    coins[user_id] = get_coins(user_id) + amount

# ---------- PLAYER DATA ----------
names = ["Messi", "Ronaldo", "Neymar", "Mbappe", "De Bruyne", "Benzema", "Modric"]
clubs = ["PSG", "Real Madrid", "Barcelona", "Man City", "Bayern", "Inter Miami"]
nations = ["Argentina", "Portugal", "France", "Brazil", "Spain", "Croatia"]
positions = ["CF", "SS", "AMF", "LWF", "RWF", "CMF"]

# ---------- BOT READY ----------
@bot.event
async def on_ready():
    print(f"✅ Bot is online as {bot.user}")

# ---------- COINS COMMAND ----------
@bot.command()
async def coins(ctx):
    await ctx.send(f"💰 You have {get_coins(ctx.author.id)} coins")

# ---------- DAILY ----------
@bot.command()
async def daily(ctx):
    add_coins(ctx.author.id, 500)
    await ctx.send("🎁 Daily reward: +500 coins added!")

# ---------- SPIN SYSTEM ----------
@bot.command()
async def spin(ctx, amount: int = 1):
    cost = amount * 100

    if not spend_coins(ctx.author.id, cost):
        await ctx.send("💀 SAT ERROR: Not enough coins")
        return

    results = []

    for _ in range(amount):

        name = random.choice(names)
        club = random.choice(clubs)
        nation = random.choice(nations)
        pos = random.choice(positions)

        roll = random.random()

        # BIG TIME
        if roll < 0.000001:
            results.append(f"""
🌈 **BIG TIME LEGEND**
👤 {name}
🏟 ICON CLUB ERA
🌍 {nation}
📍 {pos}
💥 STADIUM EXPLODES — REALITY GLITCH
""")

        # EPIC
        elif roll < 0.0001:
            results.append(f"""
🔥 **EPIC PLAYER**
👤 {name}
🏟 {club}
🌍 {nation}
📍 {pos}
⚡ insane aura detected
""")

        # STANDARD
        else:
            results.append(f"""
😐 **STANDARD PLAYER**
👤 {name}
🏟 {club}
🌍 {nation}
📍 {pos}
😂 bro missed training again
""")

    await ctx.send("🎮 **PACK OPENING RESULTS:**\n" + "\n".join(results))

# ---------- RUN BOT (RENDER SAFE) ----------
bot.run(os.getenv("TOKEN"))
