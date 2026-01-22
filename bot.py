import discord
import requests
import time
from datetime import datetime

TOKEN = "DISCORD_TOKEN"
ROLIMONS_USER = "obscuredheaven"

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

# cache last query
CACHE = []

def get_trades(username):
    url = f"https://api.rolimons.com/players/v1/playerinfo/{username}"
    r = requests.get(url, timeout=10)
    r.raise_for_status()

    data = r.json()

    # This assumes you also pull from Rolimons trade history endpoint
    trades = data.get("recentTrades", [])

    formatted = []

    for t in trades[:6]:
        formatted.append({
            "time": t["time"],
            "p1": t["player1"]["name"],
            "p2": t["player2"]["name"],
            "rap": t["op"],
            "item": t["item"]
        })

    return formatted


def format_list(trades):
    msg = f"**:mag: Trades for `{ROLIMONS_USER}`**\n"

    for i, t in enumerate(trades, 1):
        ts = int(t["time"])
        msg += (
            f"{i}. <t:{ts}:d> | "
            f"{t['p1']} vs {t['p2']} | "
            f"OP {t['rap']} for {t['item']}**\n"
        )

    msg += "\nReply with `!<number>` to render that trade."
    return msg


def render_trade(t):
    ts = int(t["time"])

    return f"""
**Trade Details**

Date: <t:{ts}:F>

Trader 1: {t['p1']}
Trader 2: {t['p2']}

Item: {t['item']}
Overpay: {t['rap']}

Value analysis coming soon...
"""


@bot.event
async def on_message(message):
    global CACHE

    if message.author.bot:
        return

    if message.content == "!trades":
        CACHE = get_trades(ROLIMONS_USER)
        await message.channel.send(format_list(CACHE))
        return

    if message.content.startswith("!"):
        try:
            num = int(message.content[1:]) - 1
            if 0 <= num < len(CACHE):
                await message.channel.send(render_trade(CACHE[num]))
        except:
            pass


bot.run(TOKEN)
