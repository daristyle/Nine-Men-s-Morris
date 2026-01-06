import pygame
from domain.

class GUI:
    def __init__(self):
        pygame.init()
        self.width = 800
        self.height = 800
        self.screen = pygame.display.set_mode((self.width, self.height))

        pygame.display.set_caption("Nine Men's Morris")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 20, bold=True)

        self.small_radius = 15
        self.big_radius = 30
        self.click_radius = 35
        self.colors = {
            "bg": (230, 210, 180),  # Wood-like background
            "lines": (50, 30, 10),  # Dark Brown lines
            "white_p": (240, 240, 240),  # White Piece
            "black_p": (40, 40, 40),  # Black Piece
            "highlight": (0, 255, 0),  # Green selection ring
            "text": (0, 0, 0)
        }
        self.border = 200

        self.coords = {}
        self.__generate_coords()

    def __generate_coords(self):
        cx, cy = self.width // 2, self.height // 2
        step = (min(self.width, self.height) - self.border) // 6

        rings = {
            3: ["7a", "7d", "7g", "4g", "1g", "1d", "1a", "4a"],
            2: ["6b", "6d", "6f", "4f", "2f", "2d", "2b", "4b"],
            1: ["5c", "5d", "5e", "4e", "3e", "3d", "3c", "4c"]
        }
        directions = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]

        for ring, nodes in rings.items():
            for i in range(len(nodes)):
                node = nodes[i]
                dir = directions[i]
                self.coords[node] = (cx + dir[0] * step * ring, cy + dir[1] * step * ring)

    def _draw_lines(self):
        squares = [
            ["7a", "7g", "1g", "1a"],
            ["6b", "6f", "2f", "2b"],
            ["5c", "5e", "3e", "3c"],
        ]

        for sq in squares:
            pts = [self.coords[i] for i in sq]
            pygame.draw.lines(self.screen, self.colors["lines"], True, pts, 4)

        crosses = [
            ["7d", "5d"],
            ["4g", "4e"],
            ["1d", "3d"],
            ["4a", "4c"]
        ]
        for a, b in crosses:
            pygame.draw.line(self.screen, self.colors["lines"], self.coords[a], self.coords[b], 4)

    def draw(self, board, selected_node = None, message = ""):
        self.screen.fill(self.colors["bg"])

        self._draw_lines()

        for pos, node in board.items():
            match node.status

        pygame.display.flip()
        self.clock.tick(0.1)

if __name__ == "__main__":
    GUI().draw(None)