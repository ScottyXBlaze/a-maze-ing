from mlx import Mlx
# import random
from settings import WINDOWWIDTH, WINDOWHEIGHT, WIDTH, HEIGHT, CELL_SIZE
from algo import delete_wall_between, Hunt_and_Kill


m = Mlx()


# def ft_color(param, init_ex):
#     x, y, height, color, init_ex = param
#     print(f"\n {init_ex}: {x}, {y}")
#     while x / height != 0:
#         x -= 1
#     while y / height != 0:
#         y -= 1
#     temp = x
#     while x < height + temp:
#         while y < height + temp:
#             m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)


def ft_generate_grid(param) -> list:
    width, height = param
    grid = []
    for i in range(height):
        row = []
        for j in range(width):
            row.append("F")
        grid.append(row)
    return grid


mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(mlx_ptr, WINDOWWIDTH, WINDOWHEIGHT, "A Maze Ing")


def draw_cells(tab):
    pos = [0, 0]
    for row in tab:
        print()
        for colons in row:
            print(colons, end='')
            lag = [(pos[0] + 30), (pos[1] + 30)]
            draw(colons, lag)
            pos[0] += CELL_SIZE
        pos[0] = 0
        pos[1] += CELL_SIZE


def draw(nbr, pos):
    nbr = int(nbr, 16)
    i: int = 0
    while (nbr >> i) != 0:
        if (nbr >> i) & 1 == 1:
            if i == 0:    # Nord
                for x in range(pos[0], pos[0] + CELL_SIZE):
                    m.mlx_pixel_put(mlx_ptr, win_ptr, x, pos[1], 0xff87ceeb)
            if i == 1:    # Est
                for y in range(pos[1], pos[1] + CELL_SIZE):
                    m.mlx_pixel_put(
                        mlx_ptr,
                        win_ptr,
                        pos[0] + CELL_SIZE,
                        y,
                        0xffffffff
                    )
            if i == 2:    # Sud
                for x in range(pos[0], pos[0] + CELL_SIZE):
                    m.mlx_pixel_put(
                        mlx_ptr,
                        win_ptr,
                        x,
                        pos[1] + CELL_SIZE,
                        0xff87ceeb
                    )
            if i == 3:    # Ouest
                for y in range(pos[1], pos[1] + CELL_SIZE):
                    m.mlx_pixel_put(mlx_ptr, win_ptr, pos[0], y, 0xffffffff)
        i += 1


def exit_window(_) -> None:
    m.mlx_loop_exit(mlx_ptr)


tab = ft_generate_grid((WIDTH, HEIGHT))
tab = Hunt_and_Kill(tab)
m.mlx_expose_hook(win_ptr, draw_cells, tab)
m.mlx_hook(win_ptr, 33, 0, exit_window, None)
m.mlx_loop(mlx_ptr)
