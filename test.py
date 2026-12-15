# -------- SETTINGS --------

BLUE = "2iq"
RED = "20iq"

# if the delay is set to a negative number, then the user must manually press the "enter" key to advance the game.
DELAY = -1 # second(s)

# if no one takes any pieces in this many turns, then the game is a draw
REPETITION = 100

# GUI or TUI only for gamestate visualization
GUI = True
GUI_INSTA_START = False #idk if we need this but oh well

# also hang doesnt rlly work perfectly rightn ow ill fix it

# --------------------------


from impl.engine import Game, Settings
from impl.gui import GUIBoard
from resources import *
import importlib, sys

sys.path.append("bots")
bluebot = importlib.import_module(BLUE)
redbot = importlib.import_module(RED)

if __name__ == "__main__":
	game = Game()
	game.run_game(Settings(bluebot, redbot, BLUE, RED, DELAY, REPETITION, GUI, GUI_INSTA_START))
