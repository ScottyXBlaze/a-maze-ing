 *This project has been created as part of the 42 curriculum by tiana-an, nyramana.* 

# A-Maze-ing

> "A labyrinth is not a place to be lost, but a path to be found"

## Description:

Lost in a maze? A-Maze-ing generates and solves mazes from scratch and showcases algorithmic design, pathfinder, and visualization in Python.

This project provides:

* A modular maze generator (Hunt-and-Kill).
 * Three pathfinders implementations: DFS, BFS and A* .
* A small rendering layer (MLX-based) with optional animations and visual controls.

### How it works

The generator outputs hexadecimal strings that encode wall placements. Each hex value is converted to binary to determine walls for each cell. The solver modules then traverse the generated maze using the selected algorithm and can render the search and final path.

___

For pathfinders we implemented three algorithms:

* Depth-First Search (DFS) — depth-oriented exploration.
* Breadth-First Search (BFS) — level-by-level exploration (finds shortest path in unweighted grids).
 * A* (A-star) — heuristic-guided search (balances distance traveled and estimated distance to goal).

## Instructions:

### Makefile

Common targets are:

* `make install` — install project dependencies via pip.
* `make run` — run the main script using the configuration file.
* `make debug` — run the program under Python's debugger (`pdb`).
* `make clean` — remove temporary files and caches (e.g. __pycache__, .mypy_cache).
* `make lint` — run `flake8` and `mypy` with the project's preferred options.
* `make lint-strict` — stricter linting (note: the bundled `mlx` wheel has no type hints and may produce mypy warnings).

You can also run the program directly after installing dependencies:

```bash
python3 a_maze_ing.py config.conf
```

Replace `config.conf` with another configuration file if desired.

## Resources:

Helpful resources used while implementing algorithms:

 * [A* algorithm overview](https://www.youtube.com/watch?v=-L-WgKMFuhE&t=123s)
* [BFS explanation](https://www.youtube.com/watch?v=D14YK-0MtcQ)
* [DFS explanation](https://www.youtube.com/watch?v=sTRK9mQgYuc)

> ***AI usage:*** 

AI tools assisted with conceptual explanations only. All code and design decisions were implemented by us.

## File configuration:

All runtime configuration is read from the **configuration file** . Expected keys and types:

| Name | Type | Example | Valid values |
|:-----|:-----:|:-------:|:------------:|
| WIDTH | int | 20 | 1–200 |
| HEIGHT | int | 20 | 1–100 |
| ENTRY | int, int | 0, 0 | 0–(WIDTH-1), 0–(HEIGHT-1) |
| EXIT | int, int | 19, 19 | 0–(WIDTH-1), 0–(HEIGHT-1) |
| OUTPUT_FILE | str | maze_output.txt | (path or filename) |
| PERFECT | bool | True | True/False (also accepts 1/0, y/n, yes/no) |
| SEED | int | 42 | any integer |
| ANIMATION | bool | True | True/False (1/0, y/n) |
| ALGO | str | AUTO | DFS, BFS, ASTAR or AUTO |

## maze generation algorithm selection:

### ***Hunt and kill:*** 

### *Description:* 

Hunt-and-Kill combines random walk (kill) with a periodic scan (hunt) to ensure all cells are visited. It produces a perfect maze (no loops, single path between cells) with low memory overhead.

__Hunt stage:__ search for an unvisited cell that neighbors a visited cell.

__Kill stage:__ perform a randomized walk from that cell until reaching a dead end, carving passages as you go.

### *Why this algorithm?* 

* Simple to implement and memory efficient.
* Produces visually interesting mazes with good randomness.
* Works well with seed-based reproducibility.

## Reusability:

Most components are modular and reusable outside this project, just import the module (file) or the package (directory) you want to try:

#### *src/parsers.py* :
 
Used to transform string into boolean or tuple (position in 2D). 

#### *src/image/\*.xpm* :

image with custom full color in a .xpm format (used to create the background).

#### *mazegenerator/* :

Used to generate the maze, more info above. It is also used to create custom solver and have solver to solve maze independently from the mazegenerator. It need to be a 2D list of string (hexadecimal) to work.

## Team and project management:

### The roles of each team member:

All team members contributed collaboratively to the design, development, and testing of the project. Responsibilities were shared without strict role separation, allowing for continuous peer review and collective decision-making throughout the implementation process.

 ***More precision? Ok, here they are:*** 

---
 **tiana-an** 

* Implemented rendering logic that decodes hex-encoded wall data.
* Contributed to maze string generation and visual layout.
* Implemented the 42 logo rendering at the maze center.

---
 **nyramana** 

* Contributed to maze generation.
* Implemented pathfinder algorithms and solver logic.
* Led visual design, colors and animation tuning.

---

### Anticipated planning and evolution

At the beginning of the project, we first studied how the MLX library works in order to handle rendering. We then experimented with drawing maze walls based on the bits of a hexadecimal value. This approach was later combined with a random generation process, and after several adjustments and refinements, it successfully worked. Finally, we added the 42 logo at the center of the maze.

The pathfinder part was more challenging. We initially attempted to implement three algorithms (BFS, DFS, and A*) one after another, but early attempts were unsuccessful. After several iterations, we managed to successfully implement DFS, which helped us identify the key to the problem. Since we had already started working on the other algorithms, we continued refining them until they were completed successfully as well.

In the final stage, we focused on adding visual decorations to improve the overall appearance of the maze and error handling.

### What worked well and what could be improved?:

#### What Worked Well

Peer learning was effectively applied throughout the project. Collaborating and sharing knowledge helped us progress efficiently, especially when building the core features.

#### What Could Be Improved

-	Task management could have been better organized. At times, the lack of clear task distribution slowed down overall progress.  
-	Some parts of the codebase grew too large (e.g., files exceeding 300 lines), indicating that code structure and modularization can be improved.  
-	In the future, dividing work more clearly and allowing team members to focus on specific components could significantly increase productivity.  
-	Time management is another area for improvement, as better planning would help avoid last-minute pressure and uneven workload distribution

### Specific tools used:

* MLX (provided in the project) for rendering.
* Standard Python tooling: flake8, mypy, and pip for dependency management.

### Installation from source:

To generate the `.whl` and/or `.tar.gz` file from source. We have 2 solutions:

* Type `python3 -m build` in the directory that have the `pyproject.toml`
* Type `poetry build` in the directory that have the `pyproject.toml`

## Advanced Features

from what is said before, we implemented multiple pathfinder algorithms to explore different strategies for solving the maze:

---

###	 **BFS (Breadth-First Search)** :

BFS explores the maze in a systematic way, visiting all reachable neighboring cells step by step before moving further away from the starting point. Because it expands level by level, it always finds the shortest possible path in an unweighted maze. However, it can be slower and more memory-consuming since it stores many nodes during the search process.

---

###	 **DFS (Depth-First Search)** :

DFS explores one possible path as deeply as possible before backtracking when it reaches a dead end. This makes it simpler and often faster in practice, but it does not guarantee the shortest path. The result depends heavily on the order in which directions are explored, which can lead to very different solutions for the same maze.

---

###	 **A-star** :

A* improves the search efficiency by using a heuristic to estimate the distance from the current position to the goal. It combines the actual cost from the start with this estimated cost to prioritize the most promising paths. This allows it to find an optimal solution like BFS, but usually with fewer explored nodes, making it faster in large mazes.  
It is based on the following formula:  

```math
f(n) = g(n) + h(n)
```

where:  
 - g(n) is the cost from the start node to the current node  
 - h(n) is the heuristic estimation from the current node to the goal

This approach allows A* to find an optimal path like BFS, while exploring fewer nodes and improving performance in large mazes.
 ***Runtime Help / Usage Information:*** 

At runtime the program prints interactive instructions and shortcuts to control visualization, animation and color options.

## Bonus Features

 * **Multiple pathfinder Algorithms** — choose between BFS, DFS and A* .
* **Path Animation** — watch the solver discover the path in real time.
* **Customizable Visualization** — adjust colors and background during runtime.
* **Background & Color Harmony** — custom XPM-based backgrounds for consistent visuals.
* **Visited-cell Visualization** — optionally animate visited cells before drawing the final path.

---
