*This project has been created as part of the 42 curriculum by tiana-an, nyramana.*

# A-Maze-ing
> This is the way

## Description:

Lost in a maze? Not anymore. A_maze_ing generates and solves mazes from scratch — a deep dive into algorithmic thinking, memory management and path finding in Python.
A_maze_ing is a python program that generates and sovles mazes with specified algorithms and interfaces. It implements A lot of python concepts like abscract class, inheritance, debugging, packaging, new specific data structure and a lot more.

### How it works
The program generates a list of hexadecimal values representing the maze as strings.  
Each hexadecimal value is then converted to binary, which is used to determine the positions of the walls in the maze.  
___


For pathfinding, we implemented three algorithms ourselves:
-	Depth-First Search (**DFS**) – deep search
-	Breadth-First Search (**BFS**) – width search
-	A* Search (**A-star**) – A* search with heuristics

## Instruction:

### Makefile

The project includes a Makefile to simplify common tasks:

-	install: Install project dependencies using pip.
```bash
make install
```
-	run: Execute the main script of the project based on config file
```bash
make run
```
-	debug: Run the main script in debug mode using Python’s built-in debugger (pdb).
```bash
make debug
```
-	clean: Remove temporary files or caches (e.g., \_\_pycache\_\_, .mypy_cache) to maintain a clean project environment.
```bash
make clean
```
-	lint: Run code quality and type checks using flake8 . and mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs.
```bash
make lint
```  
-	lint-strict (optional): Run stricter code quality checks using flake8 . and mypy . --strict.
```bash
make lint-strict  # Note: 'mlx' is a third-party library without type hints; related mypy warnings are expected.
```

- You can also run the program manually after setting up all the requirement using make install. To do this, just run
```bash
 python3 a_maze_ing.py config.txt  # You can change the name of the config file
```

## Resources:
The following resources were helpful for understanding:
-	[A-STAR algorithm](https://www.youtube.com/watch?v=-L-WgKMFuhE&t=123s)
-	[BFS algorithm](https://www.youtube.com/watch?v=D14YK-0MtcQ)
-	[DFS algorithm](https://www.youtube.com/watch?v=sTRK9mQgYuc)

>***AI usage:***  
    AI tools were used solely for conceptual explanations and learning support. The design, implementation, and final code were developed independently.

## File configuration:

All desired configurations should be placed in config.txt:
| Name 			| Type 			| Example 			|  Value    								|
|:-----			|:------:		|:------:			|--------:									|
| WIDTH   		|   int    		|  20   			|  (0 - 100)  								|
| HEIGHT  		|   int    		|  20   			|  (0 - 50)   								|
| ENTRY   		|   int, int  	|  0, 0  			|  (0 - (WIDTH - 1)), (0 - (HEIGHT - 1))    |
| EXIT    		|   int, int  	|  19, 19 			|  (0 - (WIDTH - 1)), (0 - (HEIGHT - 1))    |
| OUTPUT_FILE  	|   str    		|  maze_output.txt  |  None  									|
| PERFECT  		|   bool   		|  True   			|  True/False 1/0 y/n yes/no  				|
| SEED   		|   int    		|  42   			|  (0 for random)  							|
| ANIMATION   	|   bool   		|  True   			|  True/False 1/0 y/n yes/no  				|
| ALGO   		|   str   		|  AUTO   			|  DFS, BFS, ASTAR or AUTO  				|

## maze generation algorithm selection:
### ***`Hunt and kill:`***

### *Description:*
Hunt and kill is a popular algorithm to generate maze. It has two main stage: `hunt` and `kill` stage to make sure every cell is visited and linked with all other cells without having loops (perfect maze)

__`Hunt` stage__:
This hunt or search for unvisited cells that has a visited neighbor   
__`Kill` stage__:
Generate path with all the unvisited cells until it reaches a dead-end 

### *why?:*

The **Hunt-and-Kill** algorithm was selected due to its simplicity of implementation, low memory overhead, and its ability to generate perfect mazes—that is, mazes without loops and with a unique path between any two points.

Additionally, it provides a well-balanced combination of randomness and structural coherence, resulting in visually and functionally effective maze layouts.

Another key advantage is its compatibility with seed-based generation, allowing for reproducible results. Furthermore, the algorithm offers a level of control over the generation process, particularly in guiding directional behavior during the hunt phase, enabling us to tailor the output to specific requirements.

## Reusability:

All functions are reusable, with the exception of those defined in a_maze_ing.py and input_validation.py, which are specifically tailored to input handling and application-specific logic.

Several parts of the code are designed to be reusable across different contexts:

-	Maze generation logic:
The implementation of the Hunt-and-Kill algorithm is modular and independent of input/output. This allows it to be reused in other projects requiring maze generation, regardless of how the maze is displayed or stored.
-	Grid and data structures:
The representation of the maze (e.g., grid, cells, neighbors handling) is generic and can be adapted for other grid-based problems such as pathfinding, simulations, or games.
-	Functions responsible for tasks like neighbor selection, boundary checking, or movement logic are decoupled and can be reused in similar algorithms (e.g., DFS, Prim’s algorithm).
-	Algorithm customization hooks:
The ability to adjust direction priorities or hunting strategies makes the core algorithm flexible and reusable for variations or extensions without modifying its structure.

Overall, the code emphasizes separation of concerns, making each component reusable, testable, and adaptable to other applications.

## Team and project management:

### The roles of each team member:
All team members contributed collaboratively to the design, development, and testing of the project. Responsibilities were shared equally, without strict role separation, allowing for continuous peer review and collective decision-making throughout the implementation process.

***More precision? Ok, here they are:***
---
**`tiana-an`**:
-	developed the function that renders walls by interpreting the bits of a hexadecimal parameter, determining which walls to display.
-	contributed to the maze generation process as string.
-	was responsible for implementing the 42 logo at the center of the maze.
---
**`nyramana`**:
-	contributed to the maze generation process as string.
-	was mainly responsible for the development of the pathfinding algorithm in the maze.
-	was responsible for the maze visual design, including colors and animations...
---
### Anticipated planning and evolution

At the beginning of the project, we first studied how the MLX library works in order to handle rendering. We then experimented with drawing maze walls based on the bits of a hexadecimal value. This approach was later combined with a random generation process, and after several adjustments and refinements, it successfully worked. Finally, we added the 42 logo at the center of the maze.

The pathfinding part was more challenging. We initially attempted to implement three algorithms (BFS, DFS, and A*) one after another, but early attempts were unsuccessful. After several iterations, we managed to successfully implement BFS, which helped us identify the key to the problem. Since we had already started working on the other algorithms, we continued refining them until they were completed successfully as well.

In the final stage, we focused on adding visual decorations to improve the overall appearance of the maze.

## Specific tools used:

The project used the **MLX library**, provided in the subject, for rendering and graphical display of the maze.

## Advanced Features

from what is said before, we implemented multiple pathfinding algorithms to explore different strategies for solving the maze:

---
-	BFS (Breadth-First Search):  
BFS explores the maze in a systematic way, visiting all reachable neighboring cells step by step before moving further away from the starting point. Because it expands level by level, it always finds the shortest possible path in an unweighted maze. However, it can be slower and more memory-consuming since it stores many nodes during the search process.
---
-	DFS (Depth-First Search):  
DFS explores one possible path as deeply as possible before backtracking when it reaches a dead end. This makes it simpler and often faster in practice, but it does not guarantee the shortest path. The result depends heavily on the order in which directions are explored, which can lead to very different solutions for the same maze.
---
-	A* (A-star):  
A* improves the search efficiency by using a heuristic to estimate the distance from the current position to the goal. It combines the actual cost from the start with this estimated cost to prioritize the most promising paths. This allows it to find an optimal solution like BFS, but usually with fewer explored nodes, making it faster in large mazes.  
It is based on the following formula:  
f(n) = g(n) + h(n)  
where:  
g(n) is the cost from the start node to the current node
h(n) is the heuristic estimation from the current node to the goal

This approach allows A* to find an optimal path like BFS, while exploring fewer nodes and improving performance in large mazes.
---

***Runtime Help / Usage Information:***  
During execution, the program displays helpful instructions in the terminal, as certain command-line options modify the behavior of the project. These options allow the user to control or adjust specific features, making the application more flexible and easier to use.

## Bonus Features

The project includes several advanced optional features that enhance user experience and functionality:

-	**Multiple Pathfinding Algorithms**: Implementation of three distinct pathfinding strategies (BFS, DFS, and A*) enables users to compare different solution approaches and choose based on their performance requirements.

-	**Path Animation**: The solution path is visualized through animated rendering, allowing users to observe the maze-solving process in real-time. Animation behavior is controlled through interactive terminal instructions during execution.

-	**Customizable Visualization**: The maze appearance can be customized through dynamic color adjustments, accessible via runtime commands displayed in the terminal during program execution.

-	**Background & Color Harmony**: The background color is customized instead of using the default black. It was selected to ensure visual consistency with the rest of the application’s color palette. This was achieved through the use of XPM files, following the structure of the provided examples.

-	**Pathfinding Visualization**: Users can observe the algorithm’s progression in real time by enabling visited cell animation, which displays all visited cells in the window before rendering the final path. This feature can be toggled via runtime commands shown in the terminal during program execution.