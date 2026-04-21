*This project has been created as part of the 42 curriculum by nyramana, tiana-an.*

# MazeGenerator:

## Description:

MazeGenerator is a simple library that generates a maze from a given configuration.
The maze is represented as a 2D grid, where each cell is stored as an hexadecimal integer.

### Interpretation:

| Direction | Bit index (LSB) |
| --- | ---: |
| North | 0 |
| East | 1 |
| South | 2 |
| West | 3 |

The bit `1` means the wall is closed, and the bit `0` means the wall is open.

### Example:

- `16` (`1111`) has every direction closed
- `0` (`0000`) has every direction open
- `13` (`1101`) has the east wall closed
- `6` (`0110`) is open to the east and south, and closed in the other directions

### Algorithm:

#### HUNT AND KILL

The Hunt-and-Kill algorithm is an iterative, cell-based method used to generate perfect mazes.
It balances the organic paths of depth-first search with the structure of grid-based methods.

#### Step by step

1. **Start**: Choose a random starting cell and mark it as visited.
2. **Kill mode**: Perform a random walk from the current cell. At each step, move to an adjacent unvisited neighbor, carve a path by removing the wall, and mark the new cell as visited. Repeat until the current cell has no unvisited neighbors.
3. **Hunt mode**: Scan the grid, usually from top-left to bottom-right, to find an unvisited cell adjacent to at least one visited cell. If found, carve a path to its visited neighbor, mark it as visited, and make it the current cell again.
4. **Termination**: The algorithm ends when the hunt scan completes without finding any more unvisited cells.

#### Imperfect maze

Creating an imperfect maze is simple. After generating a perfect maze with the Hunt-and-Kill method, a random cell is selected and one of its walls is removed.

This design makes it possible to reproduce the same maze with a seed and to control how many cells are altered.

## Instruction:

1. Install the `.whl` or `.tar.gz` package, or copy the folder into your project.
2. Import the `mazegenerator` library.
3. Create a generator and use its methods to generate a maze.


 - You can also use `pip install .`
### Example:

```python
from mazegenerator import Mazegenerator

generator = MazeGenerator((20, 20), perfect=True)

# Generate the maze in a 2D list format
maze = generator.generate_maze(seed=42)

for grid in maze:
    for line in grid:
        print(line, end="")
    print()
```

### Available methods:

```python
# Generate a grid full of the character `F`
_ = generator.generate_grid()

# Return all the cells to form the 42 positions to the cells
_ = generator.get_forty_two_positions()

# Generate the maze
_ = generator.generate_maze(seed=42)

# Return the last generated maze
_ = generator.get_maze()
```

### Solver:

####	 **BFS (Breadth-First Search)** :

BFS explores the maze in a systematic way, visiting all reachable neighboring cells step by step before moving further away from the starting point. Because it expands level by level, it always finds the shortest possible path in an unweighted maze. However, it can be slower and more memory-consuming since it stores many nodes during the search process.

```python
from mazegenerator import BFSSolver

solver = BFSSolver()

```
---

####	 **DFS (Depth-First Search)** :

DFS explores one possible path as deeply as possible before backtracking when it reaches a dead end. This makes it simpler and often faster in practice, but it does not guarantee the shortest path. The result depends heavily on the order in which directions are explored, which can lead to very different solutions for the same maze.

---

####	 **A-star** :

A* improves the search efficiency by using a heuristic to estimate the distance from the current position to the goal. It combines the actual cost from the start with this estimated cost to prioritize the most promising paths. This allows it to find an optimal solution like BFS, but usually with fewer explored nodes, making it faster in large mazes.  
It is based on the following formula:  

```math
f(n) = g(n) + h(n)
```

where:  
 - g(n) is the cost from the start node to the current node  
 - h(n) is the heuristic estimation from the current node to the goal

This approach allows A* to find an optimal path like BFS, while exploring fewer nodes and improving performance in large mazes.