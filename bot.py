"""Dice Goblin: silly mini-games for Vexa's Lab.
Commands: /coinflip /dice /8ball /rps /choose /roast"""
import os
import random

import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

PINK = 0xF472B6

# Never let the bot ping @everyone or roles, even if someone types it into /choose.
client = discord.Client(
    intents=discord.Intents.default(),
    allowed_mentions=discord.AllowedMentions(everyone=False, roles=False, users=True),
)
tree = app_commands.CommandTree(client)


def card(title, text):
    return discord.Embed(title=title, description=text, color=PINK)


# --- /coinflip -----------------------------------------------------------------

@tree.command(name="coinflip", description="Flip a coin")
async def coinflip(interaction: discord.Interaction):
    side = random.choice(["Heads 👑", "Tails 🐟"])
    await interaction.response.send_message(embed=card("🪙 Coin flip", f"It's **{side}**!"))


# --- /dice ---------------------------------------------------------------------

@tree.command(name="dice", description="Roll a die")
@app_commands.describe(sides="How many sides (default 6)")
async def dice(interaction: discord.Interaction, sides: app_commands.Range[int, 2, 1000] = 6):
    result = random.randint(1, sides)
    await interaction.response.send_message(
        embed=card("🎲 Dice", f"You rolled a **{result}** (d{sides})")
    )


# --- /8ball --------------------------------------------------------------------

EIGHT_BALL = [
    "Yes. Obviously.",
    "Absolutely, no notes.",
    "The cats say yes.",
    "Signs point to yes.",
    "Looking good, bestie.",
    "Ask again after coffee.",
    "The Wi-Fi is too weak to tell.",
    "Hmm. Maybe. Possibly. Who knows.",
    "I'm not legally allowed to answer that.",
    "Try again, I wasn't listening.",
    "No. Just no.",
    "Not a chance.",
    "Even the sharks say no. 🦈",
    "My sources (a raspberry pi) say no.",
    "Error 404: good idea not found.",
]


@tree.command(name="8ball", description="Ask the magic 8-ball a question")
@app_commands.describe(question="Your yes/no question")
async def eight_ball(interaction: discord.Interaction, question: app_commands.Range[str, 1, 200]):
    answer = random.choice(EIGHT_BALL)
    await interaction.response.send_message(
        embed=card("🎱 Magic 8-ball", f"**Q:** {question}\n**A:** {answer}")
    )


# --- /rps ----------------------------------------------------------------------

RPS = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


@tree.command(name="rps", description="Rock, paper, scissors against the bot")
@app_commands.describe(choice="Your move")
@app_commands.choices(choice=[
    app_commands.Choice(name="🪨 Rock", value="rock"),
    app_commands.Choice(name="📄 Paper", value="paper"),
    app_commands.Choice(name="✂️ Scissors", value="scissors"),
])
async def rps(interaction: discord.Interaction, choice: app_commands.Choice[str]):
    you = choice.value
    bot = random.choice(list(RPS))
    if you == bot:
        result = "It's a tie. Boring."
    elif BEATS[you] == bot:
        result = "You win! 🎉 Enjoy it while it lasts."
    else:
        result = "I win. 😌 Better luck next time."
    text = f"You: {RPS[you]} **{you}**\nMe: {RPS[bot]} **{bot}**\n\n{result}"
    await interaction.response.send_message(embed=card("✊ Rock, paper, scissors", text))


# --- /choose -------------------------------------------------------------------

@tree.command(name="choose", description="Can't decide? Let the bot pick")
@app_commands.describe(options="Options separated by commas, like: pizza, pasta, fries")
async def choose(interaction: discord.Interaction, options: app_commands.Range[str, 1, 500]):
    picks = [o.strip() for o in options.split(",") if o.strip()]
    if len(picks) < 2:
        await interaction.response.send_message(
            "Give me at least two options, separated by commas. 🙃", ephemeral=True
        )
        return
    await interaction.response.send_message(
        embed=card("🤔 Decision made", f"I choose: **{random.choice(picks)}**")
    )


# --- /roast --------------------------------------------------------------------
# Friendly roasts only. Nothing about looks, bodies, identity or anything real.

ROASTS = [
    "{name} writes code like the bugs are paying rent.",
    "{name}'s browser has 47 tabs open and none of them are useful.",
    "{name} still says 'it works on my machine.'",
    "{name}'s Wi-Fi password is probably 'password123'.",
    "{name} googles how to exit vim. Every time.",
    "{name} has the energy of a loading bar stuck at 99%.",
    "{name} once lost a game of rock, paper, scissors to a bot. Twice.",
    "{name}'s commit messages just say 'fix'.",
    "{name} is the reason the 'Are you sure?' button exists.",
    "{name} turns it off and on again, then turns it off again for good measure.",
    "{name} has more unfinished projects than finished sentences.",
    "{name}'s phone storage is 98% screenshots of memes.",
    "{name} types with two fingers and full confidence.",
    "{name} reads the terms and conditions. For fun.",
    "{name}'s playlist is just one song on repeat.",
    "{name} microwaves fish in the office. Probably.",
    "{name} says 'quick question' and then talks for 40 minutes.",
    "{name} has never once closed a pop-up correctly.",
    "{name} is the human version of a 'Reply All'.",
    "Even Pi-hole wouldn't block {name}. Not worth the effort.",
]


@tree.command(name="roast", description="Gently roast someone (all in good fun)")
@app_commands.describe(who="Who's getting roasted? Leave empty to roast yourself")
async def roast(interaction: discord.Interaction, who: discord.Member | None = None):
    target = who or interaction.user
    if target.id == client.user.id:
        line = "Roast me? I am a goblin living in a Raspberry Pi. I have been through enough. 🎲"
    else:
        line = random.choice(ROASTS).format(name=target.mention)
    await interaction.response.send_message(embed=card("🔥 Roasted", line))


# --- Start up ------------------------------------------------------------------

@client.event
async def on_ready():
    if GUILD_ID:
        # Syncing to one server makes new commands show up right away.
        guild = discord.Object(id=int(GUILD_ID))
        tree.copy_global_to(guild=guild)
        synced = await tree.sync(guild=guild)
    else:
        synced = await tree.sync()
    print(f"Logged in as {client.user}. {len(synced)} commands ready.")


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("No DISCORD_TOKEN found. Put it in a .env file (see .env.example).")
    client.run(TOKEN)
