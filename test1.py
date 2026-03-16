from mlx import Mlx

m = Mlx()
mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(mlx_ptr, 1000, 1000, "================")
m.mlx_clear_window(mlx_ptr, win_ptr)
def rgb(r, g, b, a):
    return (a << 24) | (r << 16) | (g << 8) | b

def animation(_):
    for _ in range(0, 20):
        m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgb(0, 255, 0, 0), "GREEN")
        m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(0, 255, 0, 0), "TEST")
        m.mlx_clear_window(mlx_ptr, win_ptr)
    for _ in range(0, 20):
        m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgb(255, 255, 255, 255), "WHITE")
        m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(255, 255, 255, 255), "TEST")
        m.mlx_clear_window(mlx_ptr, win_ptr)
    for _ in range(0, 20):
        m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgb(255, 0, 0, 0), "RED")
        m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(255, 0, 0, 0), "TEST")
        m.mlx_clear_window(mlx_ptr, win_ptr)
    for _ in range(0, 20):
        m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgb(0, 0, 255, 0), "BLUE")
        m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(0, 0, 255, 0), "TEST")
        m.mlx_clear_window(mlx_ptr, win_ptr)

def rgba(r, g, b):
    return (b << 16) | (g << 8) | (r)

def animation2(_):
    green = 0
    while green < 255:
        for _ in range(0, 20):
            m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgba(0, green, 0), "GREEN")
            m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgba(0, green, 0), "TEST")
            m.mlx_clear_window(mlx_ptr, win_ptr)
            green += 5
    blue = 0
    while blue < 255:
        for _ in range(0, 20):
            m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgba(0, 0, blue), "BLUE")
            m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgba(0, 0, blue), "TEST")
            m.mlx_clear_window(mlx_ptr, win_ptr)
            blue += 5
    red = 0
    while red < 255:
        for _ in range(0, 20):
            m.mlx_string_put(mlx_ptr, win_ptr, 104, 194, rgba(red, 0, 0), "RED")
            m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgba(red, 0, 0), "TEST")
            m.mlx_clear_window(mlx_ptr, win_ptr)
            red += 5



def gere_close(dummy):
    m.mlx_loop_exit(mlx_ptr)
m.mlx_hook(win_ptr, 33, 0, gere_close, None)
m.mlx_loop_hook(mlx_ptr, animation2, None)
m.mlx_loop(mlx_ptr)
