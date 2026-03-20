from settings import WIDTH, HEIGHT, CELL_SIZE
from mlx import Mlx


m = Mlx()
mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(
    mlx_ptr,
    WIDTH * CELL_SIZE + 1,
    HEIGHT * CELL_SIZE + 1,
    "A Maze Ing"
)


def ft_color(param):
    x_y, color, lag, init_ex = param
    x, y = x_y
    print(f"\n {init_ex}: {x}, {y}")
    x *= CELL_SIZE
    x += lag    # decalage @line ___
    y *= CELL_SIZE
    y += lag    # decalage @line |
    temp_x = x
    while x < CELL_SIZE + temp_x - lag:
        temp_y = y
        while y < CELL_SIZE + temp_y - lag:
            m.mlx_pixel_put(mlx_ptr, win_ptr, int(x), int(y), color)
            y += 1
        y = temp_y
        x += 1
