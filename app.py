from abc import ABC, abstractmethod
from random import choice

class Player(ABC):
    def __init__(self):
        self.moves = []
        self.position = (0,0)
        self.path = [self.position]

    def make_move(self):
        move = choice(self.moves)
        (x_moves, y_moves) = move
        (x_position, y_position) = self.position
        x_position += x_moves
        y_position += y_moves
        self.position = (x_position, y_position)
        self.path.append(self.position)
        return self.position

    @abstractmethod
    def level_up(self):
        pass

class Pawn(Player):
    def __init__(self):
        super().__init__()
        self.moves = [(1,0),(-1,0),(0,1),(0,-1)]

    def level_up(self):
        self.moves.extend([(1,1),(1,-1),(-1,-1),(-1,1)])
