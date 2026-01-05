from domain.Board import Board

class Repository:
    def __init__(self, board = Board()):
        self._board = board

    @property
    def board(self):
        return self._board.board

    def place(self, pos, status: Board.Status):
        self._board.place(pos, status)

    def move(self, pos_from, pos_to):
        self._board.move(pos_from, pos_to)

    def remove(self, pos):
        self._board.remove(pos)