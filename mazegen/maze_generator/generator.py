from .huntandkill import HuntAndKill


class MazeGenerator:
    def __init__(self, size, perfect=True):
        self.width = size[0]
        self.height = size[1]

        self.maze = self.generate_grid()

    def generate_grid(self) -> list:
        grid = []
        for _ in range(self.height):
            row = []
            for _ in range(self.width):
                row.append("F")
            grid.append(row)
        return grid

    def get_forty_two_positions(self):
        center_y = self.width // 2
        center_x = self.height // 2
        positions = []
        if self.width <= 8 or self.height <= 6:
            return tuple(positions)
        for i in range(3, 0, -1):
            positions.extend(
                [
                    (center_x - i + 1, center_y - 3),
                    (center_x - i + 1, center_y + 3),
                    (center_x + i - 1, center_y - 1),
                    (center_x + i - 1, center_y + 1),
                    (center_x, center_y - i),
                    (center_x, center_y + i),
                    (center_x + 2, center_y + i),
                    (center_x - 2, center_y + i),
                ]
            )
        return tuple(positions)

    def generate_maze(self, seed=None) -> list[list[str]]:
        self.maze = self.generate_grid()
        for pos in self.get_forty_two_positions():
            self.maze[pos[0]][pos[1]] = "42"
        generator = HuntAndKill(
            (self.width, self.height), self.maze, seed=seed
            )
        generator.run()
        for pos in self.get_forty_two_positions():
            self.maze[pos[0]][pos[1]] = "F"
        return self.maze
