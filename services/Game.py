from repository.Repository import Repository
from domain.Board import Board

class GameException(Exception):
    pass

class Game:
    #TODO check validity of human moves
    def __init__(self, human_status, repository = Repository(), computer = None):
        self._repo = repository
        self._computer = computer

        self._human_status = human_status
        self._computer_status = Board.Status.BLACK
        if human_status == Board.Status.BLACK:
            self._computer_status = Board.Status.WHITE

        self._human_soldiers = 0
        self._computer_soldiers = 0
        self._human_finished_soldiers = False
        self._computer = False

    def human_place(self, pos):
        if self._human_finished_soldiers:
            raise GameException("Soldiers already placed")

        self._repo.place(pos, self._human_status)

        self._human_soldiers += 1
        if self._human_soldiers >= 9:
            self._human_finished_soldiers = True

    def computer_place(self):
        pos = self._computer.get_place(self._repo.board)

        self._repo.place(pos, self._computer_status)

        self._computer_soldiers += 1

        if self._computer_soldiers >= 9:
            self._computer_finished_soldiers = True

    def human_move(self, pos_from, pos_to):
        if not self._human_finished_soldiers:
            raise GameException("Place all the soldiers first")

        self._repo.move(pos_from, pos_to)

    def computer_move(self):
        if not self._computer_finished_soldiers:
            raise GameException("Place all the soldiers first")

        pos_from, pos_to = self._computer.get_move(self._repo.board)

        self._repo.move(pos_from, pos_to)

    def human_remove(self, pos):
        self._repo.move(pos)

        self._computer_soldiers -= 1

    def computer_remove(self):
        pos = self._computer.get_remove(self._repo.board)

        self._repo.remove(pos)

        self._human_soldiers -= 1

    def is_won(self):
        return (self._human_finished_soldiers and self._computer_finished_soldiers and
                (self._human_soldiers <= 2 or self._computer_soldiers <= 2))
