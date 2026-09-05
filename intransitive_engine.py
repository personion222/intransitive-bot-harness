import string
from resources import State


DIRECTIONS = (
	(-1, -1), (-1, 0), (-1, 1),
	(0, -1), (0, 1),
	(1, -1), (1, 0), (1, 1)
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
PLAYER = {
	1: '\033[34mBlue\033[0m',
	-1: '\033[31mRed\033[0m',
	0: 'N/A'
}

class Game:
	def __init__(self):
		# in board, blue player is stored as myPaper/myRock/myScissors
		self.board = [[State.empty] * 9 for _ in range(9)]
		self.game_reset()

	def game_reset(self):
		for i in range(9):
			for j in range(9):
				self.board[i][j] = State.empty

		self.board[1][5] = self.board[2][6] = self.board[3][7] = State.opRock
		self.board[1][4] = self.board[2][5] = self.board[3][6] = self.board[4][7] = State.opPaper
		self.board[2][4] = self.board[3][5] = self.board[4][6] = State.opScissors
		self.board[5][1] = self.board[6][2] = self.board[7][3] = State.myRock
		self.board[4][1] = self.board[5][2] = self.board[6][3] = self.board[7][4] = State.myPaper
		self.board[4][2] = self.board[5][3] = self.board[6][4] = State.myScissors

		self.cur_player = 1 # use 1 as blue and -1 as red
		self.winner = 0

	def print_board(self):
		'''prints gamestate'''
		if self.winner:
			print(f"{PLAYER[self.winner]} wins!")
		else:
			print(f"\n{PLAYER[self.cur_player]} to move!")
		for ridx, r in enumerate(self.board):
			print(f"\033[32m{9 - ridx}\033[0m", end=' ')
			print(' '.join((PRINTKEY[square] for square in r)))
		print("\033[32m  " + ' '.join(list(string.ascii_uppercase[:9])) + "\033[0m")

	def surrounding_tiles(self, r, c):
		'''returns in-bounds movement tiles for any coordinate'''
		tiles = []
		for direction in DIRECTIONS:
			tile_r, tile_c = r + direction[0], c + direction[1]
			if 0 <= tile_r <= 8 and 0 <= tile_c <= 8:
				tiles.append((tile_r, tile_c))

		return tiles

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
	
	def play_move(self, src, dst):
		'''plays move, returns None if success, otherwise an error msg
		'''

		# convert to tuple so that you can do src==dst
		src = tuple(src)
		dst = tuple(dst)

		# check move distance
		if abs(src[0]-dst[0]) > 1 or abs(src[0]-dst[0]) > 1 or src == dst:
			return f"{PLAYER[self.cur_player]}\033[33m CHEATED: did not move to a neighbouring cell  >:("

		srcstate = self.board[src[0]][src[1]]
		dststate = self.board[dst[0]][dst[1]]

		# check empty cell interaction
		if srcstate == State.empty:
			return f"{PLAYER[self.cur_player]}\033[33m CHEATED: interacted with an empty cell  >:("

		# check opponent piece interaction
		if self.cur_player == 1:
			if not 1 <= srcstate <= 3:
				return f"{PLAYER[self.cur_player]}\033[33m CHEATED: interacted with opponent's piece  >:("
		elif self.cur_player == -1:
			if not 4 <= srcstate <= 6:
				return f"{PLAYER[self.cur_player]}\033[33m CHEATED: interacted with opponent's piece  >:("

		if not self.can_move(srcstate, dststate):
			return f"{PLAYER[self.cur_player]}\033[33m CHEATED: cant move there bruh >:("
		
		self.board[dst[0]][dst[1]] = srcstate
		self.board[src[0]][src[1]] = State.empty

		if 1 <= self.board[0][8] <= 3:
			self.winner = 1
		if 4 <= self.board[8][0] <= 6:
			self.winner = -1

		self.cur_player *= -1 # flip current player
		return 0

	def run_game(self, bluef, redf):
		self.game_reset()
		self.print_board()
		while not self.winner:
			if self.cur_player == 1:
				result = self.play_move(*bluef())
			else:
				result = self.play_move(*redf())

			if result is not None:
				print(result)
				return

			self.print_board()