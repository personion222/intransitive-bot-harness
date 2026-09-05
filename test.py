# -------- SETTINGS --------

blue = "20iq"
red = "2iq"

# if the delay is set to a negative number, then the user must manually press the "enter" key to advance the game.
delay = 1 # second(s)

# if no one takes any pieces in this many turns, then the game is a draw
repetition = 100

# --------------------------


from impl.engine import Game
from resources import *
import importlib

bluebot = importlib.import_module(f"bots.{blue}")
redbot = importlib.import_module(f"bots.{red}")

game = Game()
game.run_game(bluebot, redbot, delay, repetition)