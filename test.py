from mlx import Mlx
from settings import WINDOWWIDTH, WINDOWHEIGHT

m = Mlx()

tableau = [
    list("ffffff"),
    list("ffffff"),
    list("ffffff"),
    list("ffffff"),
    list("ffffff"),
    list("ffffff"),
    list("ffffff"),
]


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


def draw_cells(tableau):
    pos = [0, 0]
    for row in tableau:
        for colons in row:
            draw(colons, pos)
            pos[0] += 20
        pos[0] = 0
        pos[1] += 20


def draw(nbr, pos):
    nbr = int(nbr, 16)
    i: int = 0
    while (nbr >> i) != 0:
        if (nbr >> i) & 1 == 1:
            if i == 0:    # Nord
                for x in range(pos[0], pos[0] + 20):
                    m.mlx_pixel_put(mlx_ptr, win_ptr, x, pos[1], 0xffffffff)
            if i == 1:    # Est
                for y in range(pos[1], pos[1] + 20):
                    m.mlx_pixel_put(mlx_ptr, win_ptr, pos[0] + 20, y, 0xffffffff)
            if i == 2:    # Sud
                for x in range(pos[0], pos[0] + 20):
                    m.mlx_pixel_put(mlx_ptr, win_ptr, x, pos[1] + 20, 0xffffffff)
            if i == 3:    # Ouest
                for y in range(pos[1], pos[1] + 20):
                    m.mlx_pixel_put(mlx_ptr, win_ptr, pos[0], y, 0xffffffff)
        i += 1


def exit_window(_) -> None:
    m.mlx_loop_exit(mlx_ptr)


m.mlx_expose_hook(win_ptr, draw_cells, tableau)
m.mlx_hook(win_ptr, 33, 0, exit_window, None)
m.mlx_loop(mlx_ptr)
