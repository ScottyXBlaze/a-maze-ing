import random
from utils import ft_color
from settings import WIDTH, HEIGHT


def link_with_visited(tableau, pos):
    visited_directions = check_directions_visited(tableau, pos)
    if not visited_directions:
        return tableau
    direction = random.choice(visited_directions)
    if direction == "N":
        tableau = delete_wall_between(tableau, pos, (pos[0] - 1, pos[1]))
    elif direction == "E":
        tableau = delete_wall_between(tableau, pos, (pos[0], pos[1] + 1))
    elif direction == "S":
        tableau = delete_wall_between(tableau, pos, (pos[0] + 1, pos[1]))
    elif direction == "W":
        tableau = delete_wall_between(tableau, pos, (pos[0], pos[1] - 1))
    return tableau


def check_directions_visited(tableau, pos):
    visited = []
    if pos[0] > 0 and tableau[pos[0] - 1][pos[1]] != "F":
        visited.append("N")
    if pos[1] < WIDTH - 1 and tableau[pos[0]][pos[1] + 1] != "F":
        visited.append("E")
    if pos[0] < HEIGHT - 1 and tableau[pos[0] + 1][pos[1]] != "F":
        visited.append("S")
    if pos[1] > 0 and tableau[pos[0]][pos[1] - 1] != "F":
        visited.append("W")
    if visited:
        return visited
    return None


def hunt(tableau):
    for i in range(HEIGHT):
        for j in range(WIDTH):
            if tableau[i][j] == "F":
                visited_neighbors = check_directions_visited(tableau, (i, j))
                if visited_neighbors:
                    return (i, j)
    return None


def delete_wall(tableau, pos, direction):
    # direction can be "N", "E", "S", "W"
    # transform the hexa in bits to know which wall to delete
    # 0 (LSB) North
    # 1 East
    # 2 South
    # 3 West (MSB)
    position = bin(int(tableau[pos[0]][pos[1]], 16))[2:].zfill(4)
    if direction == "N":
        position = position[:-1] + "0"
    elif direction == "E":
        position = position[:-2] + "0" + position[-1]
    elif direction == "S":
        position = position[:-3] + "0" + position[-2:]
    elif direction == "W":
        position = "0" + position[1:]
    tableau[pos[0]][pos[1]] = hex(int(position, 2))[2:].upper()
    return tableau


def delete_wall_between(tableau, pos1, pos2):
    if pos1[0] == pos2[0]:  # same row
        if pos1[1] < pos2[1]:  # pos1 is to the left of pos2
            tableau = delete_wall(tableau, pos1, "E")
            tableau = delete_wall(tableau, pos2, "W")
        else:  # pos1 is to the right of pos2
            tableau = delete_wall(tableau, pos1, "W")
            tableau = delete_wall(tableau, pos2, "E")
    else:  # same column
        if pos1[0] < pos2[0]:  # pos1 is above pos2
            tableau = delete_wall(tableau, pos1, "S")
            tableau = delete_wall(tableau, pos2, "N")
        else:  # pos1 is below pos2
            tableau = delete_wall(tableau, pos1, "N")
            tableau = delete_wall(tableau, pos2, "S")
    return tableau


def check_directions_unvisited(tableau, pos):
    unvisited = []
    if (
        pos[0] > 0
        and pos[0] < HEIGHT
        and tableau[pos[0] - 1][pos[1]] == "F"
    ):
        unvisited.append("N")
    if (
        pos[1] < WIDTH - 1
        and pos[1] > 0
        and tableau[pos[0]][pos[1] + 1] == "F"
    ):
        unvisited.append("E")
    if (
        pos[0] < HEIGHT - 1
        and pos[0] > 0
        and tableau[pos[0] + 1][pos[1]] == "F"
    ):
        unvisited.append("S")
    if (
        pos[1] > 0
        and pos[1] < WIDTH
        and tableau[pos[0]][pos[1] - 1] == "F"
    ):
        unvisited.append("W")
    if unvisited:
        return unvisited
    return None


def generate_path(tableau, pos) -> list:
    starting_point = pos
    authorized_directions = check_directions_unvisited(tableau, starting_point)
    while authorized_directions:
        direction = random.choice(authorized_directions)
        if direction == "N":
            starting_point = (starting_point[0] - 1, starting_point[1])
            if (starting_point in forty_two_position):
                tableau[starting_point[0]][starting_point[1]] = "F"
                return tableau
            tableau = delete_wall_between(
                tableau,
                starting_point,
                (starting_point[0] + 1,
                 starting_point[1])
            )
        elif direction == "E":
            starting_point = (starting_point[0], starting_point[1] + 1)
            if (starting_point in forty_two_position):
                tableau[starting_point[0]][starting_point[1]] = "F"
                return tableau
            tableau = delete_wall_between(
                tableau,
                starting_point,
                (starting_point[0], starting_point[1] - 1)
            )
        elif direction == "S":
            starting_point = (starting_point[0] + 1, starting_point[1])
            if (starting_point in forty_two_position):
                tableau[starting_point[0]][starting_point[1]] = "F"
                return tableau
            tableau = delete_wall_between(
                tableau,
                starting_point,
                (starting_point[0] - 1, starting_point[1])
            )
        elif direction == "W":
            starting_point = (starting_point[0], starting_point[1] - 1)
            if (starting_point in forty_two_position):
                tableau[starting_point[0]][starting_point[1]] = "F"
                return tableau
            tableau = delete_wall_between(
                tableau,
                starting_point,
                (starting_point[0], starting_point[1] + 1)
            )
        authorized_directions = check_directions_unvisited(
            tableau,
            starting_point
        )
    return tableau


forty_two_position = []
for i in range(3, 0, -1):
    forty_two_position.append(((WIDTH / 2 - 3), (HEIGHT / 2 - i)))
    forty_two_position.append(((WIDTH / 2 + 3), (HEIGHT / 2 - i)))
    forty_two_position.append(((WIDTH / 2 - 1), (HEIGHT / 2 + i)))
    forty_two_position.append(((WIDTH / 2 + 1), (HEIGHT / 2 + i)))
    forty_two_position.append(((WIDTH / 2 - i), (HEIGHT / 2)))
    forty_two_position.append(((WIDTH / 2 + i), (HEIGHT / 2)))
    forty_two_position.append(((WIDTH / 2 + i), (HEIGHT / 2 + 3)))
    forty_two_position.append(((WIDTH / 2 + i), (HEIGHT / 2 - 3)))


for pos in forty_two_position:
    ft_color((pos, 0xf6ffffff, 0, "42"))


def Hunt_and_Kill(tableau):
    position = random.randint(0, HEIGHT - 1), random.randint(0, WIDTH - 1)
    tableau = generate_path(tableau, position)

    position = hunt(tableau)
    while position:
        direction = check_directions_visited(tableau, position)
        if direction:
            tableau = link_with_visited(tableau, position)
            tableau = generate_path(tableau, position)
        else:
            raise Exception(f"No visited neighbors found for cell \
at {position}")
        position = hunt(tableau)
    for (x, y) in forty_two_position:
        tableau[int(y)][int(x)] = "F"
    return tableau
