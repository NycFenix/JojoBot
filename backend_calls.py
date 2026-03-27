import discord
from discord.ext import commands
import random



intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

stat_ranks = {

    "A": 3,
    "B": 2,
    "C": 1,
    "D": -2,
    "E": -3
}


def roll():
    "Simplest d-20 dice roll"
    return random.randrange(1,20)


def action_roll(rank: str) -> tuple:
    '''Action Roll dependant on a stat rank'''

    rank_number = stat_ranks[rank]


    rolls = []
    
    for _ in range(abs(rank_number)):
        r = roll()
        rolls += [r]

    return (rolls, max(rolls)) if rank_number > 0 else (rolls, min(rolls))            

    

class InitiativeTracker:
    '''Initiative that manages initiative order'''
    def __init__(self):
        ini_header = "TURN ORDER"
        self.ini = [ini_header]