import random

SIZE = 10
WALL_CHANCE = 0.25
SEED = 1

random.seed(SEED)

grid = []
for r in range(SIZE):
    row = []
    for c in range(SIZE):
        if random.random() < WALL_CHANCE:
            row.append(1)
        else:
            row.append(0)
    grid.append(row)

# keep the start and goal corners free
grid[0][0] = 0
grid[SIZE - 1][SIZE - 1] = 0

for row in grid:
    for cell in row:
        if cell == 1:
            print("#", end=" ")
        else:
            print(".", end=" ")
    print()