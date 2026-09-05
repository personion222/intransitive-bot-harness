from engine import Game
from resources import *
import sys, importlib


# -------- SETTINGS --------

blue = "2iq"
red = "20iq"

# if the delay is set to a negative number, then the user must manually press the "enter" key to advance the game.
delay = 1 # second(s)

# --------------------------


bluebot = importlib.import_module(f"bots.{blue}")
redbot = importlib.import_module(f"bots.{red}")


game = Game()
game.run_game(bluebot, redbot, delay)

print()