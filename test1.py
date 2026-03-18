from mlx import Mlx
from settings import WINDOWWIDTH, WINDOWHEIGHT

m = Mlx()
mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(mlx_ptr, WINDOWWIDTH, WINDOWHEIGHT, "Titre")


def draw(dumpy):
    for y in range(60, 520, 20):
        for x in range(60, 500):
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, 0xffffffff)
        x = 0
    for x in range(60, 520, 20):
        for y in range(60, 500):
            m.mlx_pixel_put(mlx_ptr, win_ptr, x, y, 0xffffffff)
        y = 0
    # for x in range(0, 399):
    #     m.mlx_pixel_put(mlx_ptr, win_ptr, x, 399, 0xffffffff)
    # for y in range(0, 399):
    #     m.mlx_pixel_put(mlx_ptr, win_ptr, 399, y, 0xffffffff)


def exit_window(_) -> None:
    m.mlx_loop_exit(mlx_ptr)


m.mlx_expose_hook(win_ptr, draw, None)
m.mlx_hook(win_ptr, 33, 0, exit_window, None)
m.mlx_loop(mlx_ptr)
