This is a simple implementation of Conway's Game of Life in PyGame. It was my first ever Python project, and I'm still proud of it after almost two years. 
If you don't know what Conway's Game of Life conists of, here is a simple explanation: 

Conway's Game of Life is a cellular automaton (a mathematical model in which the preservation of "life" follows simple rules) carried out in a 2D grid. 
Each cell in the grid has two possible states: it is either dead or alive. The rules which dictate whether or not a cell stays alive are the following: 

1. Any live cell with fewer than two live neighbors dies. (Note: The term "neighbors" refers to the eight cells surrounding a particular cell.)
2. Any cell with two or three live neighbors lives on to the next generation.
3. Any live cell with more than three live neighbors dies.
4. Any dead cell with exactly three live neighbors becomes a live cell.

The only thing the player needs to do is to set up the initial configuration of live and dead cells, and these rules will make the rest happen. 
A generation is an instance in which the rules are applied. This implementation in particular  can continue for as many generations as the player wants. 
As generations pass, interesting and beautiful patterns will emerge on the grid, demonstrating that complex rules aren't needed for a game to unfold into something fascinating. 

In this implementation in particular, live cells are represented in fluorescent green, whereas dead cells are colored in black.
The initial configuration is set up by selecting cells in the grid, which is initially completely filled with dead cells.
Once the initial configuration is complete, all the user has to do is push the space bar for generations to start passing. One can push
the space bar again in order for the game to pause, and the configuration of the cells can be changed if desired. 
You can also click on a live cell to "kill" it during the initial configuration or while the game is paused. 

Enjoy!
