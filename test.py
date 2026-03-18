from mlx import Mlx
from settings import WINDOWWIDTH, WINDOWHEIGHT

m = Mlx()


def close_window(dummy):
    m.mlx_loop_exit(mlx_ptr)


def draw_grid(param):
    for x in range(0, 500, 20):
        for y in range(500):
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, 0x00FF00)
    for y in range(0, 500, 20):
        for x in range(500):
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, 0x00FF00)
    return 0


mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(mlx_ptr, WINDOWWIDTH, WINDOWHEIGHT, "Titre")


def draw(dumpy):
    if (nbr >> )
    for y in range(60, 520, 20):
        for x in range(60, 500):
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, 0xffffffff)
        x = 0
    for x in range(60, 520, 20):
        for y in range(60, 500):
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, 0xffffffff)
        y = 0


def exit_window(_) -> None:
    m.mlx_loop_exit(mlx_ptr)


m.mlx_expose_hook(win_ptr, draw, None)
m.mlx_hook(win_ptr, 33, 0, exit_window, None)
m.mlx_loop(mlx_ptr)
