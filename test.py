# -------- SETTINGS --------

blue = "20IQ"
red = "2IQ"

# if the delay is set to a negative number, then the user must manually press the "enter" key to advance the game.
delay = 1 # second(s)

# if no one takes any pieces in this many turns, then the game is a draw
repetition = 100

# --------------------------


from impl.engine import Game
from resources import *
import importlib, sys

sys.path.append("bots")
bluebot = importlib.import_module(blue)
redbot = importlib.import_module(red)

game = Game()
game.run_game(bluebot, redbot, delay, repetition)