from mlx import Mlx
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
win_ptr = m.mlx_new_window(mlx_ptr, 500, 500, "Grille Fixe")

m.mlx_hook(win_ptr, 33, 0, close_window, None)
m.mlx_loop_hook(mlx_ptr, draw_grid, None)
m.mlx_loop(mlx_ptr)
