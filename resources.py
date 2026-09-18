'''
Import this file before coding your bot.

Example usage:

if board[row][column] == State.myScissors:
    can_take_rock = True
else:
    can_take_rock = False

'''


import enum


class State(enum.Enum):
    empty = 0

    myScissors = 1
    myRock = 2
    myPaper = 3

    opScissors = 4
    opRock = 5
    opPaper = 6
