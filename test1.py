from mlx import Mlx

m = Mlx()
mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(mlx_ptr, 1000, 1000, "================")
m.mlx_clear_window(mlx_ptr, win_ptr)


def draw_line(_):
    for len in range(100, 1000):
        m.mlx_pixel_put(mlx_ptr, win_ptr, 100, len, rgb(0, 255, 0))
        for i in range(0, 20):
            m.mlx_pixel_put(mlx_ptr, win_ptr, 100 + i, len, rgb(0, 255, 0))


def rgb(r, g, b):
    return (b << 16) | (g << 8) | (r)


def animation(_):
    # for green in range(0, 255, 5):
    #     m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgb(0, green, 0), "GREEN")
    #     m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(0, green, 0), "__")
    #     m.mlx_clear_window(mlx_ptr, win_ptr)
    # for blue in range(0, 255, 5):
    #     m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgb(0, 0, blue), "BLUE")
    #     m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(0, 0, blue), "__")
    #     m.mlx_clear_window(mlx_ptr, win_ptr)
    # for red in range(0, 255, 5):
    y = 0
    for y in range(0, 1000, 20):
        temp = y
        for x in range(0, 1000, 20):
            if x / 10 == 0:
                for y in range(0, 1000):
                    m.mlx_string_put(mlx_ptr, win_ptr, x, y, rgb(255, 0, 0), "|")
                continue
                y = temp
            m.mlx_string_put(mlx_ptr, win_ptr, x, y, rgb(255, 0, 0), "__")
    
    #    m.mlx_clear_window(mlx_ptr, win_ptr)


def gere_close(dummy):
    m.mlx_loop_exit(mlx_ptr)


m.mlx_hook(win_ptr, 33, 0, gere_close, None)
m.mlx_loop_hook(mlx_ptr, animation, None)
# m.mlx_loop_hook(mlx_ptr, draw_line, None)
m.mlx_loop(mlx_ptr)
