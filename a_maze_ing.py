import random
import sys
from typing import Any
from time import sleep

import mlx

from mazegen import MazeGenerator
from src.input_validation import MazeConfig, load_config
from src.mazesolver import MazeSolver


def rgba(r: int, g: int, b: int, a: int = 255) -> int:
    return (a << 24) | (r << 16) | (g << 8) | b


class ImgData:
    """Structure for image data"""

    def __init__(self, size: int = 0) -> None:
        self.img = None
        self.size = size
        self.data = None
        self.sl = 0  # size line
        self.bpp = 0  # bits per pixel
        self.iformat = 0


class Main:
    """The main program"""

    def __init__(self) -> None:
        """Every Initialisation starts here"""

        self.show_help()

        self.config: MazeConfig = self.get_input()

        self.cell_size = 19

        self.horizontal_line = ImgData(self.cell_size)
        self.vertical_line = ImgData(self.cell_size)

        self.color_choices = [
            (rgba(236, 102, 102), rgba(137, 169, 238), rgba(255, 255, 255)),
            (rgba(255, 111, 105), rgba(222, 248, 255), rgba(127, 229, 186)),
            (rgba(44, 43, 72), rgba(25, 41, 156), rgba(32, 43, 122)),
            (rgba(107, 170, 117), rgba(203, 255, 77), rgba(179, 57, 81)),
            (rgba(222, 165, 197), rgba(241, 136, 140), rgba(249, 209, 220)),
        ]
        self.color_choice = random.choice(self.color_choices)

        self.showed_path = 0

        self.m: Any = mlx.Mlx()

        self.maze_generator = MazeGenerator(
            (self.config["WIDTH"], self.config["HEIGHT"]),
            perfect=self.config["PERFECT"],
        )
        self.maze: list[list[str]] = self.maze_generator.generate_maze(
            seed=self.config["SEED"]
        )

        self.maze_solver = MazeSolver(
            self.maze,
            (
                self.config["ENTRY"][1],
                self.config["ENTRY"][0],
            ),  # Convert (x,y) to (row,col)
            (
                self.config["EXIT"][1],
                self.config["EXIT"][0],
            ),  # Convert (x,y) to (row,col)
        )

        self.mlx_ptr: Any = self.m.mlx_init()
        self.width, self.height = self.get_window_size()
        self.win_mlx: Any = self.m.mlx_new_window(
            self.mlx_ptr, self.width, self.height, "A-Maze-Ing!"
        )

        image = self.m.mlx_xpm_file_to_image(self.mlx_ptr, "image.xpm")
        if not image:
            print("Error: Failed to load image.xpm")
            sys.exit(1)

        (
            self.horizontal_line.img,
            self.horizontal_line.size,
            self.horizontal_line.size,
        ) = image
        print(image)
        (
            self.horizontal_line.data,
            self.horizontal_line.bpp,
            self.horizontal_line.sl,
            self.horizontal_line.iformat,
        ) = self.m.mlx_get_data_addr(self.horizontal_line.img)

    def get_window_size(self) -> tuple[int, int]:
        """Return the best size of the window

        Returns:
            tuple[int, int]: The width and height of the window
        """
        width = self.config["WIDTH"] * self.cell_size + 2
        height = self.config["HEIGHT"] * self.cell_size + 2
        return (width, height)

    def show_help(self) -> None:
        print("=== Welcome to the world of maze ===")
        print("Instruction:")
        print("S - Show/Hide path")
        print("G - Generate new maze")
        print("O - Write the output in a file")
        print("C - Change the color of the maze")

    def draw(
        self, nbr_str: str, pos: tuple[int, int], color: int = rgba(255, 255, 255)
    ) -> None:
        """Draw a cell on the window

        Args:
            nbr (str): the number in hexa to be printed
            pos (tuple[int, int]): the position of the cell
            color (int, optional): the color of the cell
        """
        nbr: int = int(nbr_str, 16)
        i = 0
        while (nbr >> i) != 0:
            if ((nbr >> i) & 1) == 1:
                if i == 0:  # Nord
                    for x in range(pos[0], pos[0] + self.cell_size):
                        self.m.mlx_pixel_put(
                            self.mlx_ptr, self.win_mlx, x, pos[1], color
                        )
                if i == 1:  # Est
                    for y in range(pos[1], pos[1] + self.cell_size):
                        self.m.mlx_pixel_put(
                            self.mlx_ptr,
                            self.win_mlx,
                            pos[0] + self.cell_size,
                            y,
                            color,
                        )
                if i == 2:  # Sud
                    for x in range(pos[0], pos[0] + self.cell_size):
                        self.m.mlx_pixel_put(
                            self.mlx_ptr,
                            self.win_mlx,
                            x,
                            pos[1] + self.cell_size,
                            color,
                        )
                if i == 3:  # Ouest
                    for y in range(pos[1], pos[1] + self.cell_size):
                        self.m.mlx_pixel_put(
                            self.mlx_ptr, self.win_mlx, pos[0], y, color
                        )
            i += 1

    def get_input(self) -> MazeConfig:
        """Get the input from the config file

        Returns:
            dict: the dictionnary that contains every settings
        """
        if len(sys.argv) != 2:
            print("Error: Missing config file argument.")
            print("Usage: python a_maze_ing.py <config_file>")
            sys.exit(1)
        else:
            return load_config(sys.argv[1])

    def draw_cells(self, maze: list[list[str]], color: int) -> None:
        """Draw every cell on the window

        Args:
            maze (list): the maze you want to draw
        """
        pos: list[int] = [0, 0]
        for row in maze:
            for colons in row:
                lag = (pos[0], pos[1])
                self.draw(colons, lag, color)
                pos[0] += self.cell_size
            pos[0] = 0
            pos[1] += self.cell_size
        for logo_pos in self.maze_generator.get_forty_two_positions():
            self.color_cell(
                (logo_pos[1] * self.cell_size, logo_pos[0] * self.cell_size),
                self.color_choice[1],
            )
        self.color_cell(
            (
                self.config["ENTRY"][0] * self.cell_size,
                self.config["ENTRY"][1] * self.cell_size,
            ),
            rgba(0, 0, 255),
        )
        self.color_cell(
            (
                self.config["EXIT"][0] * self.cell_size,
                self.config["EXIT"][1] * self.cell_size,
            ),
            rgba(255, 0, 255),
        )

    def draw_path(self, path: str, color: int) -> None:
        """Draw the path on the window

        Args:
            path (str): the path you want to follow
        """
        x = self.config["ENTRY"][0] * self.cell_size
        y = self.config["ENTRY"][1] * self.cell_size
        path_color: int = color
        line_thickness: int = 2

        start_center: tuple[int, int] = self.cell_center((x, y))
        self.draw_thick_segment(start_center, start_center, path_color, line_thickness)

        for direction in path:
            old_pos: tuple[int, int] = (x, y)
            if direction == "N":
                y -= self.cell_size
            elif direction == "E":
                x += self.cell_size
            elif direction == "S":
                y += self.cell_size
            elif direction == "W":
                x -= self.cell_size
            else:
                continue
            self.draw_thick_segment(
                self.cell_center(old_pos),
                self.cell_center((x, y)),
                path_color,
                line_thickness,
            )

    def show_path(self, path: str, color: int) -> None:
        if self.config["ANIMATION"]:
            tmp_path: str = ""
            for dir in path:
                tmp_path += dir
                self.draw_path(tmp_path, color)
                self.m.mlx_do_sync(self.mlx_ptr)
                sleep(0.05)
        else:
            self.draw_path(path, color)

    def cell_center(self, pos: tuple[int, int]) -> tuple[int, int]:
        """Calculate the center of the maze

        Args:
            pos (tuple[int, int]): the position of the cell in the grid

        Returns:
            tuple[int, int]: the position of the center on the window
        """
        return (
            pos[0] + (self.cell_size // 2),
            pos[1] + (self.cell_size // 2),
        )

    def draw_thick_segment(
        self, start: tuple[int, int], end: tuple[int, int], color: int, thickness: int
    ) -> None:
        x1, y1 = start
        x2, y2 = end
        half = thickness // 2
        if x1 == x2:
            y_min, y_max = sorted((y1, y2))
            for x in range(x1 - half, x1 + half + 1):
                for y in range(y_min, y_max + 1):
                    self.m.mlx_pixel_put(self.mlx_ptr, self.win_mlx, x, y, color)
        elif y1 == y2:
            x_min, x_max = sorted((x1, x2))
            for x in range(x_min, x_max + 1):
                for y in range(y1 - half, y1 + half + 1):
                    self.m.mlx_pixel_put(self.mlx_ptr, self.win_mlx, x, y, color)

        # sleep(0.05)

    def color_cell(self, pos: tuple[int, int], color: int) -> None:
        for x in range(
            pos[0] + 2,
            pos[0] + self.cell_size - 2,
        ):
            for y in range(
                pos[1] + 2,
                pos[1] + self.cell_size - 2,
            ):
                self.m.mlx_pixel_put(self.mlx_ptr, self.win_mlx, x, y, color)

    def get_maze_output(self, file_path: str | None = None) -> None:
        maze = ""
        path = self.maze_solver.solve_as_string()
        for row in self.maze:
            for cell in row:
                maze += cell
            maze += "\n"
        entry = str(self.config["ENTRY"][0]) + "," + str(self.config["ENTRY"][1])
        exit = str(self.config["EXIT"][0]) + "," + str(self.config["EXIT"][1])
        with open(file_path or "maze.txt", "w") as f:
            f.write(maze)
            f.write("\n")
            f.write(entry)
            f.write("\n")
            f.write(exit)
            f.write("\n")
            f.write(path if path is not None else "No solution")

    def exit_window(self, _: object) -> None:
        self.m.mlx_loop_exit(self.mlx_ptr)

    def new_maze(self, _: object) -> None:
        self.maze = self.maze_generator.generate_maze()
        self.maze_solver.set_new_maze(self.maze)
        self.m.mlx_clear_window(self.mlx_ptr, self.win_mlx)
        self.draw_cells(self.maze, self.color_choice[0])
        if self.showed_path:
            path = self.maze_solver.solve_as_string()
            self.show_path(path, self.color_choice[2])

    def hide_path(self) -> None:
        self.m.mlx_clear_window(self.mlx_ptr, self.win_mlx)
        self.draw_cells(self.maze, self.color_choice[0])

    def give_output_file(self) -> None:
        self.get_maze_output(self.config["OUTPUT_FILE"])

    def change_color(self):
        if not self.color_choices:
            self.color_choices = [
                (rgba(236, 102, 102), rgba(137, 169, 238), rgba(255, 255, 255)),
                (rgba(255, 111, 105), rgba(222, 248, 255), rgba(127, 229, 186)),
                (rgba(44, 43, 72), rgba(25, 41, 156), rgba(32, 43, 122)),
                (rgba(107, 170, 117), rgba(203, 255, 77), rgba(179, 57, 81)),
                (rgba(222, 165, 197), rgba(241, 136, 140), rgba(249, 209, 220)),
            ]

        self.color_choice = random.choice(self.color_choices)
        self.color_choices.remove(self.color_choice)

        self.m.mlx_clear_window(self.mlx_ptr, self.win_mlx)
        self.draw_cells(self.maze, self.color_choice[0])

        if self.showed_path:
            path = self.maze_solver.solve_as_string()
            self.show_path(path, self.color_choice[2])

    def key_pressed(self, keynum: int, _: object) -> None:
        if keynum == 103:
            self.new_maze(_)
        elif keynum == 115:
            if not self.showed_path:
                path = self.maze_solver.solve_as_string()
                self.show_path(path, self.color_choice[2])
                self.showed_path = 1
            else:
                self.hide_path()
                self.showed_path = 0
        elif keynum == 113:
            self.exit_window(_)
        elif keynum == 111:
            self.give_output_file()
        elif keynum == 99:
            self.change_color()

    def run(self) -> None:
        self.draw_cells(self.maze, self.color_choice[0])
        self.m.mlx_hook(self.win_mlx, 33, 0, self.exit_window, None)
        self.m.mlx_key_hook(self.win_mlx, self.key_pressed, None)
        self.m.mlx_loop(self.mlx_ptr)


if __name__ == "__main__":
    try:
        main = Main()
        main.run()
    except KeyboardInterrupt:
        print("===== Bye!!!! =====")
