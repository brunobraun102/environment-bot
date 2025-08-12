import discord
import random
import os
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

slownik = {
    "zolty": [
        "plastikowe butelki",
        "kartony po napojach",
        "plastikowe zakrętki",
        "kapsle",
        "plastikowe torebki",
        "plastikowe worki", 
        "plastikowe reklamówki",
        "plastikowe opakowania",
        "puszki",
        "drobny złom",
        "żelaza",
        "metale",
        "plastikowe naczynia"
        "plastikowe sztućce",
        "styropian"
    ],
    "niebieski": [
        "gazety", 
        "czasopisma",
        "katalogi", 
        "prospekty",
        "papier",
        "książki",
        "torebki papierowe",
        "papier pakowy",
        "pudełka kartonowe",
        "tektura"
    ]
    # reszta kolorow do uzupelnienia

}


@bot.command()
async def segregacja(ctx, *args):
    rodzaj_odpadu = ' '.join(args)
    if rodzaj_odpadu in slownik["zolty"]:
        await ctx.send("zolty")
    elif rodzaj_odpadu in slownik["niebieski"]:
        await ctx.send("niebieski")
    # reszta kolorow do uzupelnienia
    else:
        await ctx.send("Odpad niestandardowy, skontaktuj sie z odpowiednim urzedem")

bot.run("my-awesome-token")