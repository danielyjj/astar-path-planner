import random
import heapq

SIZE = 10
WALL_CHANCE = 0.25
SEED = 1

START = (0, 0)
GOAL = (SIZE - 1, SIZE - 1)

random.seed(SEED)

# build the grid: 0 = floor, 1 = wall
grid = []
for r in range(SIZE):
    row = []
    for c in range(SIZE):
        if random.random() < WALL_CHANCE:
            row.append(1)
        else:
            row.append(0)
    grid.append(row)

# keep the start and goal free
grid[START[0]][START[1]] = 0
grid[GOAL[0]][GOAL[1]] = 0

# print the map
for r in range(SIZE):
    for c in range(SIZE):
        if (r, c) == START:
            print("S", end=" ")
        elif (r, c) == GOAL:
            print("G", end=" ")
        elif grid[r][c] == 1:
            print("#", end=" ")
        else:
            print(".", end=" ")
    print()

def get_neighbours(cell):
    r, c = cell
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
    neighbours = []

    for dr, dc in moves:
        nr = r + dr
        nc = c + dc
        inside = 0 <= nr < SIZE and 0 <= nc < SIZE
        if inside and grid[nr][nc] == 0:
            neighbours.append((nr, nc))

    return neighbours


print(get_neighbours((0, 0)))
print(get_neighbours((2, 1)))
print(get_neighbours((9, 9)))

def heuristic(a, b):
    r1, c1 = a
    r2, c2 = b
    return abs(r1 - r2) + abs(c1 - c2)


print(heuristic(START, GOAL))
print(heuristic((4, 4), GOAL))
print(heuristic(GOAL, GOAL))


def astar(start, goal):
    to_check = [(heuristic(start, goal), start)]
    g = {start: 0}
    came_from = {}

    while to_check:
        f, current = heapq.heappop(to_check)

        if current == goal:
            path = [current]
            while current != start:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path

        for nxt in get_neighbours(current):
            new_g = g[current] + 1
            if nxt not in g or new_g < g[nxt]:
                g[nxt] = new_g
                came_from[nxt] = current
                new_f = new_g + heuristic(nxt, goal)
                heapq.heappush(to_check, (new_f, nxt))

    return None


path = astar(START, GOAL)
if path is None:
    print("No path found")
else:
    print("Steps:", len(path) - 1)
    print(path)