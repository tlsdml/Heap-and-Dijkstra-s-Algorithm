import heapq

class tile:
    def __init__(self, x, y, cost, prev=None):
        self.x = x
        self.y = y
        self.cost = cost
        self.prev = prev

    # less than comparison func
    def __lt__(self, node):
        return self.cost < node.cost

    # string representation
    def __repr__(self):
        return f"({self.x}, {self.y}): cost {self.cost}"


def dijkstra(grid, start, goal):

    row, col = len(grid), len(grid[0])
    # initialize tile objects from input arguments (x, y) coordinates
    start_tile = tile(start[0], start[1], 0)
    goal_tile = tile(goal[0], goal[1], grid[goal[0]][goal[1]])

    # all possible moves from a tile to another
    dirs = [(-1, 0), (1, 0), (0, 1), (0, -1)]

    # initialize heap with list containing the start_tile
    heap = [start_tile]
    visited = set() # set for visited nodes
    path = [] # list to backtrack the path

    while heap:
        # pop the first one, heapq method on heap list
        node = heapq.heappop(heap)
        # record the tiles in (x, y) format or i have to write __eq__ in the class as well
        if (node.x, node.y) in visited:
            continue
        # store tiles in (x, y) format in visited nodes set
        visited.add((node.x, node.y))


        # if curr node is the goal tile
        if (node.x, node.y) == (goal_tile.x, goal_tile.y):
            # then backtrack the path with .prev attributes
            while (node.x, node.y) != (start[0], start[1]):
                path.append(node)
                node = node.prev
            # return the reverse of that path so it's from first step to last
            return path[::-1]

        # for every possible move, 
        for (x, y) in dirs:
            # calculate new coordinates
            new_x = node.x + x
            new_y = node.y + y
            # check to see if those are in bounds
            if row > new_x >= 0 and col > new_y >= 0:
                # if yea, then create an instance of tile with those new coordinates and update the cost
                next_tile = tile(new_x, new_y, node.cost + grid[new_x][new_y], node)
                heapq.heappush(heap, next_tile)


import random

# function to generate a randomized 2d grid, random dimensions size up to 40x40 with randomized cell values up to 100
def random_grid():
    row = random.randint(1, 40)
    col = random.randint(1, 40)
    return [random.choices(range(1, 100), k = col) for _ in range(row)]

# function to generate a random end title for the input 2d grid, return in (x, y) coordinates form.
def random_goal(grid):
    row, col = len(grid), len(grid[0])
    rand_x = random.randint(0, row-1)
    rand_y = random.randint(0, col-1)
    return (rand_x, rand_y)


grid = random_grid()
for r in grid:
    print(str(r) + "\n")




print(dijkstra(grid, (0, 0), random_goal(grid)))


