from engine import Game
from resources import *
import sys, importlib


# -------- SETTINGS --------

blue = "2iq"
red = "2iq"

# if the delay is set to a negative number, then the user must manually press the "enter" key to advance the game.
delay = 0 # second(s)

# if no one takes any pieces in this many turns, then the game is a draw
repetition = 100

# --------------------------


bluebot = importlib.import_module(f"bots.{blue}")
redbot = importlib.import_module(f"bots.{red}")

game = Game()
game.run_game(bluebot, redbot, delay, repetition)