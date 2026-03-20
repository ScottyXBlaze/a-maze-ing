from mlx import Mlx
from settings import (
    WIDTH,
    HEIGHT,
    CELL_SIZE,
    ENTRY,
    EXIT
)
from algo import Hunt_and_Kill


m = Mlx()
mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(
    mlx_ptr,
    WIDTH * CELL_SIZE + 1,
    HEIGHT * CELL_SIZE + 1,
    "A Maze Ing"
)


def ft_generate_grid() -> list:
    grid = []
    for _ in range(HEIGHT):
        row = []
        for _ in range(WIDTH):
            row.append("F")
        grid.append(row)
    return grid


def draw(nbr, pos):
    nbr = int(nbr, 16)
    i: int = 0
    while (nbr >> i) != 0:
        if (nbr >> i) & 1 == 1:
            if i == 0:    # Nord
                for x in range(pos[0], pos[0] + CELL_SIZE + 1):
                    # ajout de 1 pixel pour bien fusionner les 2 lines | ___
                    m.mlx_pixel_put(mlx_ptr, win_ptr, x, pos[1], 0xff87ceeb)
            if i == 1:    # Est
                for y in range(pos[1], pos[1] + CELL_SIZE + 1):
                    m.mlx_pixel_put(
                        mlx_ptr,
                        win_ptr,
                        pos[0] + CELL_SIZE,
                        y,
                        0xffffffff
                    )
            if i == 2:    # Sud
                for x in range(pos[0], pos[0] + CELL_SIZE + 1):
                    m.mlx_pixel_put(
                        mlx_ptr,
                        win_ptr,
                        x,
                        pos[1] + CELL_SIZE,
                        0xff87ceeb
                    )
            if i == 3:    # Ouest
                for y in range(pos[1], pos[1] + CELL_SIZE + 1):
                    m.mlx_pixel_put(mlx_ptr, win_ptr, pos[0], y, 0xffffffff)
        i += 1


def draw_cells(tab):
    pos = [0, 0]
    for row in tab:
        print()
        for colons in row:
            print(colons, end='')
            draw(colons, pos)
            pos[0] += CELL_SIZE
        pos[0] = 0
        pos[1] += CELL_SIZE


def ft_color(param):
    x, y, color, init_ex = param
    print(f"\n {init_ex}: {x}, {y}")
    print(CELL_SIZE)
    x *= CELL_SIZE
    print(f"x_{init_ex} = {x}")
    x += 2    # decalage miala @le line ___
    y *= CELL_SIZE
    print(f"y_{init_ex} = {y}")
    y += 2    # decalage miala @ le line |
    temp_x = x
    while x < CELL_SIZE + temp_x - 3:
        temp_y = y
        while y < CELL_SIZE + temp_y - 3:
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)
            y += 1
        y = temp_y
        x += 1


def exit_window(_) -> None:
    m.mlx_loop_exit(mlx_ptr)


tab = ft_generate_grid()
tab = Hunt_and_Kill(tab)
param_start = (ENTRY[0], ENTRY[1], 0xffffd700, "Start")
param_end = (EXIT[0], EXIT[1], 0xff800080, "end")


def final_maze(param) -> None:
    tab, param_start, param_end = param
    draw_cells(tab)
    ft_color(param_start)
    ft_color(param_end)


m.mlx_expose_hook(win_ptr, final_maze, (tab, param_start, param_end))
m.mlx_hook(win_ptr, 33, 0, exit_window, None)
m.mlx_loop(mlx_ptr)
