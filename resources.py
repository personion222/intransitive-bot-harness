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