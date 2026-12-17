import time, traceback, random
from resources import *
from impl.gui import run_mainloop
import impl.rand as rand
import multiprocessing as mp


DIRECTIONS = (
	(-1, -1), (-1, 0), (-1, 1),
	(0, -1),           (0, 1),
	(1, -1),  (1, 0),  (1, 1)
)
PRINTKEY = {
	State.empty: '\033[0m.',
	State.myPaper: '\033[34mP\033[0m',
	State.myRock: '\033[34mR\033[0m',
	State.myScissors: '\033[34mS\033[0m',
	State.opPaper: '\033[31mp\033[0m',
	State.opRock: '\033[31mr\033[0m',
	State.opScissors: '\033[31ms\033[0m',
}
OPPOSITE = {
    State.myScissors: State.opScissors,
    State.myRock: State.opRock,
    State.myPaper: State.opPaper,
    State.opScissors: State.myScissors,
    State.opRock: State.myRock,
    State.opPaper: State.myPaper,
    State.empty: State.empty
}
LOGCUTOFF = 100


class Settings:
	def __init__(self, bluebot, redbot, bluename, redname, delay, repetition, gui_enabled, gui_insta_start):
		self.bluebot = bluebot
		self.redbot = redbot
		self.bluename = bluename
		self.redname = redname
		self.delay = delay
		self.repetition = repetition
		self.gui_enabled = gui_enabled
		self.gui_insta_start = gui_insta_start


class Game:
	def __init__(self):
		# in board, blue player is stored as myPaper/myRock/myScissors
		self.board = [[State.empty] * 9 for _ in range(9)]
		self.game_reset(Game, Game) # placeholder objects for bot names

		self.hang = None

	@staticmethod
	def board_reset(board):
		for i in range(9):
			for j in range(9):
				board[i][j] = State.empty

		board[1][4] = board[2][5] = board[3][6] = board[4][7] = State.opPaper
		board[2][4] = board[3][5] = board[4][6] = State.opScissors
		board[1][5] = board[2][6] = board[3][7] = State.opRock
		board[5][1] = board[6][2] = board[7][3] = State.myRock
		board[4][1] = board[5][2] = board[6][3] = board[7][4] = State.myPaper
		board[4][2] = board[5][3] = board[6][4] = State.myScissors

	def game_reset(self, bluebot, redbot):
		self.board_reset(self.board)
		self.cur_player = 1 # use 1 as blue and -1 as red
		self.player = {
			1: f'\033[34m{bluebot.__name__}\033[0m',
			-1: f'\033[31m{redbot.__name__}\033[0m',
			0: 'N/A'
		}

		self.winner = None # None if no winners yet, 1 if blue wins, -1 if red wins, 0 if it is a draw
		self.win_reason = "game did not end yet"

		self.blue_pieces = self.red_pieces = 10

		self.boring = 0 # moves elapsed without any takes

	def print_board(self):
		'''prints gamestate'''
		if self.winner is None:
			print(f"{self.player[self.cur_player]} to move!")

		for ridx, r in enumerate(self.board):
			print(f"\033[32m{ridx}\033[0m", end=' ')
			print(' '.join((PRINTKEY[square] for square in r)))
		print("\033[32m  " + ' '.join([str(i) for i in range(9)]) + "\033[0m")

		if self.winner is not None:
			print(self.win_reason)

	@staticmethod
	def can_move(a, b):
		if b == State.empty:
			return True
		if a == State.myScissors and b == State.opPaper:
			return True
		if a == State.myRock and b == State.opScissors:
			return True
		if a == State.myPaper and b == State.opRock:
			return True
		if a == State.opScissors and b == State.myPaper:
			return True
		if a == State.opRock and b == State.myScissors:
			return True
		if a == State.opPaper and b == State.myRock:
			return True
		return False

	def check_stalemate(self, board):
		for r in range(9):
			for c in range(9):
				if not 1 <= board[r][c].value <= 3: continue
				for dr, dc in DIRECTIONS:
					if not (0 <= r+dr < 9 and 0 <= c+dc < 9):
						continue
					if self.can_move(board[r][c], board[r+dr][c+dc]):
						return False

		return True

	def wait_confirm(self, settings, forced = False):
		if settings.delay < 0 or forced:
			if settings.gui_enabled:
				self.hang.value = True
				while self.hang.value: pass
			else:
				input()
		else:
			time.sleep(settings.delay)

	def move_valid(self, settings, out):
		'''checks if a move is valid'''

		if not isinstance(out, (tuple, list)) or len(out) != 2:
			print(f"{self.player[1]}\033[33m PROGRAM ERROR: make_move function did not return coordinates in the form ((piece_row, piece_column), (new_row, new_column)).\nbot returned: {str(out)[:LOGCUTOFF] + ('...' if len(str(out)) > LOGCUTOFF else '')} \033[0m")
			return False
		src, dst = out
		if not isinstance(src, (tuple, list)) or len(src) != 2:
			print(f"{self.player[1]}\033[33m PROGRAM ERROR: make_move function did not return coordinates in the form ((piece_row, piece_column), (new_row, new_column)).\nbot returned: {str(out)[:LOGCUTOFF] + ('...' if len(str(out)) > LOGCUTOFF else '')} \033[0m")
			return False
		if not isinstance(dst, (tuple, list)) or len(dst) != 2:
			print(f"{self.player[1]}\033[33m PROGRAM ERROR: make_move function did not return coordinates in the form ((piece_row, piece_column), (new_row, new_column)).\nbot returned: {str(out)[:LOGCUTOFF] + ('...' if len(str(out)) > LOGCUTOFF else '')} \033[0m")
			return False
		if not (isinstance(dst[0], int) and isinstance(dst[1], int) and isinstance(src[0], int) and isinstance(src[1], int) and 0<=dst[0]<9 and 0<=dst[1]<9 and 0<=src[0]<9 and 0<=src[1]<9):
			print(f"{self.player[1]}\033[33m PROGRAM ERROR: make_move function did not return valid coordinates.\nbot returned: {str(out)[:LOGCUTOFF] + ('...' if len(str(out)) > LOGCUTOFF else '')} \033[0m")
			return False

		# convert to tuple so that you can do src==dst
		src = tuple(src)
		dst = tuple(dst)
		if self.cur_player == -1:
			src = 8-src[0], 8-src[1]
			dst = 8-dst[0], 8-dst[1]

		print(f"{self.player[self.cur_player]} Played ({src[0]},{src[1]}) -> ({dst[0]},{dst[1]}).")

		# check move distance
		if abs(src[0]-dst[0]) > 1 or abs(src[1]-dst[1]) > 1 or src == dst:
			print(f"{self.player[self.cur_player]}\033[33m CHEATED: did not move to a neighbouring cell")
			return False

		srcstate = self.board[src[0]][src[1]]
		dststate = self.board[dst[0]][dst[1]]

		# check empty cell interaction
		if srcstate == State.empty:
			print(f"{self.player[self.cur_player]}\033[33m CHEATED: interacted with an empty cell \033[0m")
			return False

		# check opponent piece interaction
		if self.cur_player == 1:
			if not 1 <= srcstate.value <= 3:
				print(f"{self.player[self.cur_player]}\033[33m CHEATED: interacted with opponent's piece \033[0m")
				return False
		elif self.cur_player == -1:
			if not 4 <= srcstate.value <= 6:
				print(f"{self.player[self.cur_player]}\033[33m CHEATED: interacted with opponent's piece \033[0m")
				return False

		if not self.can_move(srcstate, dststate):
			print(f"{self.player[self.cur_player]}\033[33m CHEATED: cant move there bruh \033[0m")
			return False

		return True

	def apply_move(self, settings, out):
		src, dst = out
		if self.cur_player == -1:
			src = 8-src[0], 8-src[1]
			dst = 8-dst[0], 8-dst[1]
		src = tuple(src)
		dst = tuple(dst)

		srcstate = self.board[src[0]][src[1]]
		dststate = self.board[dst[0]][dst[1]]

		self.boring += 0.5 # technically half a move lol
		if 1 <= dststate.value <= 3:
			self.blue_pieces -= 1
			self.boring = 0
		if 4 <= dststate.value <= 6:
			self.red_pieces -= 1
			self.boring = 0

		self.board[dst[0]][dst[1]] = srcstate
		self.board[src[0]][src[1]] = State.empty

		if 1 <= self.board[0][8].value <= 3:
			self.winner = 1
			self.win_reason = f"{self.player[self.winner]}\033[32m WINS by reaching the other side of the board. \033[0m"
		if 4 <= self.board[8][0].value <= 6:
			self.winner = -1
			self.win_reason = f"{self.player[self.winner]}\033[32m WINS by reaching the other side of the board. \033[0m"
		if self.red_pieces == 0:
			self.winner = 1
			self.win_reason = f"{self.player[self.winner]}\033[32m WINS by capturing all red pieces. \033[0m"
		if self.blue_pieces == 0:
			self.winner = -1
			self.win_reason = f"{self.player[self.winner]}\033[32m WINS by capturing all blue pieces. \033[0m"
		if self.boring >= settings.repetition:
			self.winner = 0
			self.win_reason = f"\033[35mDRAW\033[0m by not taking any pieces in {settings.repetition} moves \033[0m"

		self.cur_player *= -1 # flip current player
		return src, dst

	def run_game(self, settings):
		# function signature checks
		if not hasattr(settings.bluebot, "make_move"):
			print(f"{self.player[1]}\033[33m PROGRAM ERROR: make_move function does not exist \033[0m")
			if out := self.cheat_fallback(settings) is None: return
			return
		if not hasattr(settings.redbot, "make_move"):
			print(f"{self.player[-1]}\033[33m PROGRAM ERROR: make_move function does not exist \033[0m")
			if out := self.cheat_fallback(settings) is None: return
			return
		
		self.game_reset(settings.bluebot, settings.redbot)
		self.print_board()

		if settings.gui_enabled:
			self.hang = mp.Manager().Value('b', False)
			move_queue = mp.Queue()
			game_thread = mp.Process(target=run_mainloop, args=(self.board, settings.bluename, settings.redname, move_queue, self.hang))
			game_thread.start()

		self.wait_confirm(settings, not settings.gui_insta_start)

		while True:
			if self.winner is not None:
				break
			if self.cur_player == 1:
				func = settings.bluebot.make_move
				board = [[self.board[i][j] for j in range(9)] for i in range(9)]
			else:
				func = settings.redbot.make_move
				board = [[OPPOSITE[self.board[~i][~j]] for j in range(9)] for i in range(9)] # bitwise magic wololooo

			if self.check_stalemate(board):
				self.winner = -self.cur_player
				print(f"{self.player[self.winner]}\033[32m WINS by stalemate. \033[0m")
				self.wait_confirm(settings, True)
				break

			try:
				out = func(board)
				if self.move_valid(settings, out):
					src, dst = self.apply_move(settings, out)
				else:
					src, dst = self.apply_move(settings, self.cheat_fallback(settings))
			except BaseException as e:
				print(f"{self.player[self.cur_player]}\033[33m PROGRAM ERROR\n")
				traceback.print_exc()
				print("\033[0m", end = '')
				src, dst = self.apply_move(settings, self.cheat_fallback(settings))

			if settings.gui_enabled:
				move_queue.put((src, dst))

			self.print_board()
			self.wait_confirm(settings, self.winner is not None)

	def cheat_fallback(self, settings):
		if settings.gui_enabled:
			print('Press "enter" in the GUI to continue playing. (The engine will make a random move)')
			self.hang.value = True
			while self.hang.value: pass
		else:
			input('Press "enter" to continue playing. (The engine will make a random move)')

		if self.cur_player == 1:
			board = [[self.board[i][j] for j in range(9)] for i in range(9)]
		else:
			board = [[OPPOSITE[self.board[~i][~j]] for j in range(9)] for i in range(9)] # bitwise magic wololooo

		return rand.make_move(board)