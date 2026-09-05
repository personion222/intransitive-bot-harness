"""
example bot: 20iq.py
strategy: moves towards the goal as much as possible
"""


from resources import *


DIRECTIONS = [ # all of the changes in (row, column) allowed for a single move
	(-1, -1), (-1, 0), (-1, 1),
	(0, -1), (0, 1),
	(1, -1), (1, 0), (1, 1)
]

def surrounding_tiles(row, col):
    '''returns in-bounds movement tiles for any coordinate'''
    tiles = []
    for change_in_row, change_in_col in DIRECTIONS:
        new_row, new_col = row + change_in_row, col + change_in_col
        if 0 <= new_row <= 8 and 0 <= new_col <= 8:
            tiles.append((new_row, new_col))

    return tiles

def get_moves(board):
    '''returns all valid moves ((piece_row, piece_column), (new_row, new_column)) in a list'''
    moves = []
    for piece_row in range(9):
        for piece_col in range(9):
            for new_row, new_col in surrounding_tiles(piece_row, piece_col):
                piece = board[piece_row][piece_col]
                dest = board[new_row][new_col]

                if piece != State.myScissors and piece != State.myRock and piece != State.myPaper:
                    continue # if the piece does not belong to the bot, dont move it lol

                if dest == State.empty:
                    moves.append(((piece_row, piece_col), (new_row, new_col)))
                elif piece == State.myScissors and dest == State.opPaper:
                    moves.append(((piece_row, piece_col), (new_row, new_col)))
                elif piece == State.myRock and dest == State.opScissors:
                    moves.append(((piece_row, piece_col), (new_row, new_col)))
                elif piece == State.myPaper and dest == State.opRock:
                    moves.append(((piece_row, piece_col), (new_row, new_col)))
            # print(piece_moves)]

    return moves


def make_move(board):
    moves = get_moves(board)

    best = None # track the current move that ends up closest to row 0, column 8
    best_dist = 999

    for ((piece_row, piece_col), (new_row, new_col)) in moves:
        dist = max(new_row, 8 - new_col)
        if dist < best_dist:
            best = ((piece_row, piece_col), (new_row, new_col))
            best_dist = dist

    return best