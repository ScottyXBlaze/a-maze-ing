from mlx import Mlx

m = Mlx()
mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(mlx_ptr, 1000, 1000, "================")
m.mlx_clear_window(mlx_ptr, win_ptr)
def rgb(r, g, b):
    return (r << 16) | (g << 8) | b

def animation(_):
    for _ in range(0, 20):
        m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(255, 255, 255), "TEST")
        m.mlx_clear_window(mlx_ptr, win_ptr)
    for _ in range(0, 20):
        m.mlx_string_put(mlx_ptr, win_ptr, 34, 34, rgb(0, 0, 255), "TEST")
        m.mlx_clear_window(mlx_ptr, win_ptr)
def gere_close(dummy):
    m.mlx_loop_exit(mlx_ptr)
m.mlx_hook(win_ptr, 33, 0, gere_close, None)
m.mlx_loop_hook(mlx_ptr, animation, None)
m.mlx_loop(mlx_ptr)
