# -------- SETTINGS --------

BLUE = "2iq"
RED = "2iq"

# if the delay is set to a negative number, then the user must manually press the "enter" key to advance the game.
DELAY = .01 # second(s)

# if no one takes any pieces in this many turns, then the game is a draw
REPETITION = 100

# GUI or TUI only for gamestate visualization
GUI = True

# --------------------------


from impl.engine import Game
from impl.gui import GUIBoard
from resources import *
import importlib, sys

sys.path.append("bots")
bluebot = importlib.import_module(BLUE)
redbot = importlib.import_module(RED)

if __name__ == "__main__":
	game = Game()
	game.run_game(bluebot, redbot, DELAY, REPETITION, GUI)
