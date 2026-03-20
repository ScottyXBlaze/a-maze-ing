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
    x, y, color, init_ex = param
    print(f"\n {init_ex}: {x}, {y}")
    x *= CELL_SIZE
    x += 2    # decalage @line ___
    y *= CELL_SIZE
    y += 2    # decalage @line |
    temp_x = x
    while x < CELL_SIZE + temp_x - 3:
        temp_y = y
        while y < CELL_SIZE + temp_y - 3:
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)
            y += 1
        y = temp_y
        x += 1
