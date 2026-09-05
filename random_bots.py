from intransitive_engine import Game
from random import choice
from time import sleep

game = Game()
game.print_board()
moves = game.get_moves()
state = True

while moves and state:
	piece = choice(tuple(moves.keys()))
	state = game.play_move(piece, choice(moves[piece]))
	moves = game.get_moves()
	game.print_board()
