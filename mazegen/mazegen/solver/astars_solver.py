"""Module that contain the ASTAR solver."""

import heapq
from typing import List, Tuple, Optional
from .base_solver import BaseSolver


class AStarSolver(BaseSolver):
    """A Stars algorithm.

    It is probably the most used algo to solve path efficiently. it gives the
    most optimal path without checking all the cells of the maze, it is faster
    than BFS because of his pathfinders method and can be easily implemented
    with some easy math

    Args:
        BaseSolver (Class): The base of all the solver
    """

    def heuristic(self, pos: Tuple[int, int]) -> int:
        """Calculate the distance of the pos-end with the Manhattan distance.

        Args:
            pos (Tuple[int, int]): the position to do the math

        Returns:
            int: the distance between the pos and the ending
        """
        return abs(pos[0] - self._ending[0]) + abs(pos[1] - self._ending[1])

    def solve(self) -> Optional[List[str]]:
        """Solve the entire maze.

        It calculate the cost of each cell using a formula and prioritize the
        cell that has the minimal cost estimation to finish the maze, it can
        optimize the program because we don't have to checks every cells but
        we can still find the most optimal path.

        Returns:
            Optional[List[str]]: the path in a list or None if no path was
            found
        """
        start: tuple[int, int] = self._starting
        goal: tuple[int, int] = self._ending

        open_set: list[tuple[int, int, tuple[int, int], list[str]]] = []

        heapq.heappush(open_set, (0 + self.heuristic(start), 0, start, []))

        visited: set[tuple[int, int]] = set()
        self._visited_cells = []

        while open_set:
            _, cost_so_far, current, path = heapq.heappop(open_set)

            if current in visited:
                continue

            visited.add(current)
            if not current == self._starting and not current == self._ending:
                self._visited_cells.append(current)

            if current == goal:
                return path

            for direction, neighbor in self.neighbors(current):
                if neighbor in visited:
                    continue

                new_cost: int = cost_so_far + 1

                new_path: list[str] = path + [direction]

                priority: int = new_cost + self.heuristic(neighbor)

                heapq.heappush(
                    open_set, (priority, new_cost, neighbor, new_path)
                )

        return None

    def solve_as_string(self) -> str:
        """Solve the maze and transform the path into a string.

        Returns:
            str: the formatted string
        """
        path = self.solve()
        if path is None:
            return ""
        return "".join(path)
