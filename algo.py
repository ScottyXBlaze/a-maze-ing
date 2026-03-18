import random
from settings import WIDTH, HEIGHT

def hunt(tableau):
    for i in tableau:
        for j in i:
            if j == "F":
                return (tableau.index(i), i.index(j))
    return None

example = "f"
result = bin(int(example, 16))[2:].zfill(4)  # Convertit 'f' en binaire sur 4 bits
print(result)  # Affiche '1111'
# changer la valeur de 1111 en 1011
result = result[:1] + "0" + result[2:]  # Change le deuxième bit de '1111' à '0'
result = int(result, 2)  # Convertit le binaire modifié en entier
print(result)  # Affiche 11, qui correspond à '1011' en binaire



def delete_wall(tableau, pos, direction):
    tmp = tableau[pos[0]][pos[1]]
    if direction == "N":
        tmp = tmp[:0] + "0" + tmp[1:]
    elif direction == "E":
        tmp = tmp[:1] + "0" + tmp[2:]
    elif direction == "S":
        tmp = tmp[:2] + "0" + tmp[3:]
    elif direction == "W":
        tmp = tmp[:3] + "0" + tmp[4:]
    tableau[pos[0]][pos[1]] = hex(int(tmp, 2))[2:]
    return tableau
    

def Hunt_and_Kill(tableau):
    starting_point = (random.randint(0, HEIGHT - 1), random.randint(0, WIDTH - 1))


    # While there are unvisited cells:
    # Select a random unvisited neighbor of the current cell. If there is at least one unvisited neighbor:
    # Remove the wall between the current cell and the chosen neighbor, mark the neighbor as part of the maze, and make the neighbor the current cell.
    # If there are no unvisited neighbors, enter the "hunt" mode: scan the grid for an unvisited cell that is adjacent to a visited cell. If such a cell is found, remove the wall between it and the adjacent visited cell, mark it as part of the maze, and make it the current cell. If no such cell is found, the algorithm is complete.
    
    return tableau
