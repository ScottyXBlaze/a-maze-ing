from mlx import Mlx


class ImgData:
    """Structure for image data"""
    def __init__(self):
        self.img = None
        self.width = 0
        self.height = 0
        self.data = None
        self.sl = 0  # size line
        self.bpp = 0  # bits per pixel
        self.iformat = 0 # endian format


if __name__ == "__main__":
    m = Mlx()
    mlx_ptr = m.mlx_init()
    win_ptr = m.mlx_new_window(mlx_ptr, 800, 600, "Hello World")
    image1 = ImgData()
    image1.width = 800
    image1.height = 600
    image1.img = m.mlx_new_image(mlx_ptr, image1.width, image1.height)
    image1.data, image1.bpp, image1.sl, image1.iformat = m.mlx_get_data_addr(image1.img)
    print(image1.data, image1.bpp, image1.sl, image1.iformat)
    print(f"Size of the line {image1.sl} / width {image1.width} =",image1.sl / image1.width)

    for i in range(image1.sl * image1.height):  # Loop through each pixel (assuming 4 bytes per pixel)
        image1.data[i] = 100  # Set all pixels to white

    m.mlx_put_image_to_window(mlx_ptr, win_ptr, image1.img, 0, 0)
    m.mlx_loop(mlx_ptr)
    print(len(image1.data)/ (image1.sl))
