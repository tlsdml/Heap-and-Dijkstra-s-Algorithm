planning: we take in 2d grid, starting tile, ending tile. The goal is to return the path from starting tile to target tile with most efficient cost. In order to do so, we have to implement dijkstra's so that it also keeps track of what tiles it went through to get there as well.  

The input form would be (x, y) coordinates for start and goal arguments. grid would look like 2d array with each tile's own cost  

Heap automatically guarantees that first pop() of the target node will be through the most efficient path so I could just wait for the target node to be popped and backtrack the path.  

My logic is to not calculate the most efficient cost for every other node from starting tile but just to keep track of the path until i get to the target tile. I'd still need the cost to make sure heap is in order to guarantee the most efficient way to the target tile.

while heap is not empty, which means there is still unvisited tiles we haven't checked before reaching the goal tile, we pop the next node, if it's already visited, then we skip it, if not, then just continue. We add it to visited set with their coordinate tuple. 
Check if it is the goal tile, if true then we have to backtrack the path and reverse list of path and return it. If false, then we pop all tiles reachable from current node that's valid into the heap. Repeat the process. it is guaranteed to hit the end tile at some point unless the input was invalid and the end tile is unreachable.

I decided to make a class for tile since i thought it would be easier to organize it that way