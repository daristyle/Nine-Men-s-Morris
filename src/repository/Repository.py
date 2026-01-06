from domain.Board import Board

class Repository:
    def __init__(self, board = Board()):
        self._board = board

    @property
    def board(self):
        return self._board

    def place(self, pos, status: Board.Status):
        """
        Places a soldier of type status on position pos
        Raises Mill if there is a mill
        Raises BoardException if the position is invalid
        """
        self._board.place(pos, status)

    def move(self, pos_from, pos_to):
        """
        Moves the soldier from pos_from to pos_to
        Raises Mill if there is a mill
        Raises BoardException if either position is invalid
        """
        self._board.move(pos_from, pos_to)

    def remove(self, pos):
        """
        Removes a soldier from position pos
        Raises BoardException if the position is invalid or if it is free
        """
        self._board.remove(pos)