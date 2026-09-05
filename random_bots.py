from intransitive_engine import Game
from random import choice
from time import sleep

game = Game()
game.print_board()
state = True

while True:
	piece = choice(tuple(moves.keys()))
	state = game.play_move(piece, choice(moves[piece]))
	moves = game.get_moves()
	game.print_board()
