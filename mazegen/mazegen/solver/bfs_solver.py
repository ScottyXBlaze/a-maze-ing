"""Module that contain the BFS solver."""

from collections import deque
from typing import List, Optional

from .base_solver import BaseSolver


class BFSSolver(BaseSolver):
    """The BFS algorithm is a popular algorithm that solve maze.

    It give the most optimal path, even if it consume a lot of
    processor, it is easy to implement and understand making it
    beginner-friendly

    Args:
        BaseSolver (class): The base of all the solver
    """

    def solve(self) -> Optional[List[str]]:
        """Solve the entire maze.

        It explores the maze level by level, checking every cell at the
        current distance before moving to the next one. That is what makes
        BFS able to find the shortest path.

        Returns:
            Optional[List[str]]: the path in a list or None if no path was
            found
        """
        if (
            not self._maze
            or not self._is_valid_pos(*self._starting)
            or not self._is_valid_pos(*self._ending)
        ):
            return None

        if self._starting == self._ending:
            return []

        queue: deque[tuple[tuple[int, int], list[str]]] = deque(
            [(self._starting, [])]
        )
        visited: set[tuple[int, int]] = {self._starting}
        self._visited_cells = []

        while queue:
            current, path = queue.popleft()

            if current == self._ending:
                return path

            for direction, neighbor in self.neighbors(current):
                if neighbor in visited:
                    continue

                visited.add(neighbor)
                if neighbor != self._ending:
                    self._visited_cells.append(neighbor)

                queue.append((neighbor, path + [direction]))

        return None

    def solve_as_string(self) -> str:
        """Solve the maze and return the path as a string.

        Returns:
            str: The start-end path of the maze
        """
        path = self.solve()
        if path is None:
            return ""
        return "".join(path)
