from mlx import Mlx
from settings import WINDOWWIDTH, WINDOWHEIGHT, WIDTH, HEIGHT, ENTRY, EXIT
from algo import delete_wall


m = Mlx()

# Tableau 2D représentant la grille hexadécimale de l'image
maze_grid = [
    list("9515391539551795151151153"),
    list("EBABAE812853C1412BA812812"),
    list("96A8416A84545412AC4282C2A"),
    list("C3A83816A9395384453A82D02"),
    list("96842A852AC07AAD13A8283C2"),
    list("C1296C43AAB83AA92AA8686BA"),
    list("92E853968428444682AC12902"),
    list("AC3814452FA83FFF82C52C42A"),
    list("85684117AFC6857FAC1383D06"),
    list("C53AD043AFFFAFFF856AA8143"),
    list("91441294297FAFD501142C6BA"),
    list("AA912AC3843FAFFF82856D52A"),
    list("842A8692A92B8517C4451552A"),
    list("816AC384468285293917A9542"),
    list("C416928513C443A828456C3BA"),
    list("91416AA92C393A82801553AAA"),
    list("A81292AA814682C6A8693C6AA"),
    list("A8442C6C2C1168552C16A9542"),
    list("86956951692C1455416928552"),
    list("C545545456C54555545444556")
]

# Exemple pour accéder à une valeur spécifique (ligne 0, colonne 0)
# valeur = maze_grid[0][0] # Retourne '9'

# Si tu as besoin de convertir ces caractères en nombres entiers pour tes calculs :
# maze_int = [[int(char, 16) for char in row] for row in maze_grid]

def generate_maze() -> list:
    tableau = []
    for i in range(HEIGHT):
        row = []
        for j in range(WIDTH):
            row.append("F")
        tableau.append(row)
    return tableau

tableau = generate_maze()
tableau = delete_wall(tableau, (0, 0), "E")
tableau = delete_wall(tableau, (0, 0), "S")
tableau = delete_wall(tableau, (0, 1), "S")
tableau = delete_wall(tableau, (1, 0), "E")

mlx_ptr = m.mlx_init()
win_ptr = m.mlx_new_window(mlx_ptr, WINDOWWIDTH, WINDOWHEIGHT, "Titre")


def draw_cells(tableau):
    pos = [0, 0]
    for row in tableau:
        for colons in row:
            lag = [(pos[0] + 30), (pos[1] + 30)]
            draw(colons, lag)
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
