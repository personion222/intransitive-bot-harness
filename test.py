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

if not hasattr(bluebot, "make_move"):
    print(f"{PLAYER[1]}\033[33m PROGRAM ERROR: make_move function does not exist")
    sys.exit()
if not hasattr(redbot, "make_move"):
    print(f"{PLAYER[-1]}\033[33m PROGRAM ERROR: make_move function does not exist")
    sys.exit()


game = Game()
game.run_game(bluebot.make_move, redbot.make_move, delay)

print()