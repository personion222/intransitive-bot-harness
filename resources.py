'''
we will tell people writing bots to import this file for the cell state enum
i feel like using enums makes usr experience a lil better (so people building bots wont have to translate the numbers)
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