from collections import deque


class MazeSolver:
    DIR_TO_BIT = {"N": 0, "E": 1, "S": 2, "W": 3}
    DIR_TO_OFFSET = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
    DIRECTION_ORDER = ("N", "E", "S", "W")

    def __init__(
        self,
        maze: list[list[str]],
        starting: tuple[int, int],
        ending: tuple[int, int]
    ):
        self.maze = maze
        self.starting = starting
        self.ending = ending
        self.height = len(maze)
        self.width = len(maze[0]) if maze else 0

    def _is_valid_pos(self, row: int, col: int) -> bool:
        """Verify if the coordinate is in the maze

        Args:
            row (int): row in the maze
            col (int): colon in the maze

        Returns:
            bool: True if it's in the maze else false
        """
        return 0 <= row < self.height and 0 <= col < self.width

    def _cell_value(self, row: int, col: int) -> int:
        return int(self.maze[row][col], 16)

    def neighbors(
            self,
            position: tuple[int, int]
            ) -> list[tuple[str, tuple[int, int]]]:
        """Checks all the neighbors of th cell

        Args:
            position (tuple[int, int]): the position of the cell
             that we want to check

        Returns:
            list[tuple[str, tuple[int, int]]]: direciton and position of 
             the neighbors cells
        """
        row, col = position
        cell = self._cell_value(row, col)
        result = []

        for direction in self.DIRECTION_ORDER:
            bit_index = self.DIR_TO_BIT[direction]
            has_wall = ((cell >> bit_index) & 1) == 1
            if has_wall:
                continue

            dr, dc = self.DIR_TO_OFFSET[direction]
            new_row, new_col = row + dr, col + dc
            if self._is_valid_pos(new_row, new_col):
                result.append((direction, (new_row, new_col)))

        return result

    def set_new_maze(self, maze: list[list[str]]) -> None:
        self.maze = maze
        self.height = len(maze)
        self.width = len(maze[0]) if maze else 0

    def solve(self) -> list[str] | None:
        if (
            not self.maze
            or not self._is_valid_pos(*self.starting)
            or not self._is_valid_pos(*self.ending)
        ):
            return None

        if self.starting == self.ending:
            return []

        queue = deque([self.starting])
        visited = {self.starting}
        previous: dict[tuple[int, int], tuple[tuple[int, int], str]] = {}

        while queue:
            current = queue.popleft()

            if current == self.ending:
                break

            for direction, nxt in self.neighbors(current):
                if nxt in visited:
                    continue
                visited.add(nxt)
                previous[nxt] = (current, direction)
                queue.append(nxt)

        if self.ending not in visited:
            return None

        directions = []
        cursor = self.ending
        while cursor != self.starting:
            parent, direction = previous[cursor]
            directions.append(direction)
            cursor = parent
        directions.reverse()
        return directions

    def solve_as_string(self) -> str:
        path = self.solve()
        if path is None:
            return "NO PATH"
        return "".join(path)

    def solve_in_file(self, path: str = "output.txt") -> None:
        path_directions = self.solve()
        if path_directions is None:
            string = "NO PATH"
        else:
            string = "".join(path_directions)
        with open(path, "a") as f:
            # Comment:
            f.write("\n")
            f.write(string)
        # end append file
