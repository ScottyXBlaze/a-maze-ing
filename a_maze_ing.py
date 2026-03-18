from mlx import Mlx

class Window:
    def __init__(self, width, height):
        self.mlx = Mlx()
        self.width = width
        self.height = height
        self.mlx_ptr = self.mlx.mlx_init()
        self.window = self.mlx.mlx_new_window(self.mlx_ptr, width, height, "A Maze-ing")

    def draw(self):
        # Placeholder for drawing logic
        pass

    def exit_window(self):
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.window)
        self.mlx.mlx_destroy_window(self.mlx_ptr, self.window)
        self.mlx.


if __name__ == "__main__":
    window = Window(800, 600)
