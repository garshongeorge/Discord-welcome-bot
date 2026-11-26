import discord

import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()

intents.members = True

client = discord.Client(intents=intents)

@client.event

async def on_ready():

    print(f"Bot is online: {client.user}")

@client.event

async def on_member_join(member):

    try:

        await member.send(

            f"Welcome to {member.guild.name}! 🎉\n"

            "We're happy to have you here!\n"

            "Please read the server rules and enjoy your stay!"

        )

        print(f"Welcome DM sent to {member.name}")

    except discord.Forbidden:

        print(f"Could no
