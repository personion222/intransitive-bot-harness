import string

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

	def print_board(self):
		for ridx, r in enumerate(self.board):
			print(9 - ridx, end=' ')
			print(' '.join((self.printkey[square] for square in r)))
		print("  " + ' '.join(list(string.ascii_uppercase[:9])))

	def get_moves():
		for ridx, r in enumerate(self.board):
			for cidx, p in enumerate(r):
				if


game = Game()
game.print_board()
