import string

DIRECTIONS = (
	(-1, -1), (-1, 0), (-1, 1),
	(0, -1), (0, 1),
	(1, -1), (1, 0), (1, 1)
)


class Game:
	def __init__(self):
		self.board = [
			[0 for _ in range(9)],
			[0, 0, 0, 0, 2, 1, 0, 0, 0],
			[0, 0, 0, 0, 3, 2, 1, 0, 0],
			[0, 0, 0, 0, 0, 3, 2, 1, 0],
			[0, 5, 6, 0, 0, 0, 3, 2, 0],
			[0, 4, 5, 6, 0, 0, 0, 0, 0],
			[0, 0, 4, 5, 6, 0, 0, 0, 0],
			[0, 0, 0, 4, 5, 0, 0, 0, 0],
			[0 for _ in range(9)]
		]
		self.printkey = {
			0: '.',
			1: 'r',
			2: 'p',
			3: 's',
			4: 'R',
			5: 'P',
			6: 'S'
		}
		self.player_is_blue = True
		self.blue_wins = False
		self.red_wins = False

	def print_board(self):
		'''prints gamestate'''
		if self.blue_wins or self.red_wins:
			print(f"\n{'blue' if self.blue_wins else 'red'} wins!")
		else:
			print(f"\n{'blue' if self.player_is_blue else 'red'} to move!")
		for ridx, r in enumerate(self.board):
			print(9 - ridx, end=' ')
			print(' '.join((self.printkey[square] for square in r)))
		print("  " + ' '.join(list(string.ascii_uppercase[:9])))

	def surrounding_tiles(self, r, c):
		'''returns in-bounds movement tiles for any coordinate'''
		tiles = []
		for direction in DIRECTIONS:
			tile_r, tile_c = r + direction[0], c + direction[1]
			if 0 <= tile_r <= 8 and 0 <= tile_c <= 8:
				tiles.append((tile_r, tile_c))

		return tiles

	def get_moves(self):
		'''returns valid moves for current player, in dictionary {(piece_row, piece_column): [(move_row, move_column), (move_row, move_column)]}'''
		moves = {}
		for ridx, r in enumerate(self.board):
			for cidx, p in enumerate(r):
				piece_moves = []
				if p == (4 if self.player_is_blue else 1):
					for tile_r, tile_c in self.surrounding_tiles(ridx, cidx):
						if self.board[tile_r][tile_c] in {0, (3 if self.player_is_blue else 6)}:
							piece_moves.append((tile_r, tile_c))
				if p == (5 if self.player_is_blue else 2):
					for tile_r, tile_c in self.surrounding_tiles(ridx, cidx):
						if self.board[tile_r][tile_c] in {0, (1 if self.player_is_blue else 4)}:
							piece_moves.append((tile_r, tile_c))
				if p == (6 if self.player_is_blue else 3):
					for tile_r, tile_c in self.surrounding_tiles(ridx, cidx):
						if self.board[tile_r][tile_c] in {0, (2 if self.player_is_blue else 5)}:
							piece_moves.append((tile_r, tile_c))
				# print(piece_moves)
				if piece_moves: moves[(ridx, cidx)] = piece_moves

		return moves

	def play_move(self, src, dst):
		'''plays move, returns tuple (success, blue_win, red_win)'''
		moves = self.get_moves()
		if src in moves:
			if dst not in moves[src]:
				return False, self.blue_wins, self.red_wins

		if self.red_wins or self.blue_wins:
			return False

		piece = self.board[src[0]][src[1]]
		self.board[dst[0]][dst[1]] = piece
		self.board[src[0]][src[1]] = 0

		self.blue_wins = self.player_is_blue and dst[0] == 0 and dst[1] == 8
		self.red_wins = not self.player_is_blue and dst[0] == 8 and dst[1] == 0

		self.player_is_blue = not self.player_is_blue

		return True, self.blue_wins, self.red_wins
