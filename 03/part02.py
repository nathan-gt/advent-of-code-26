grid = []
nbSquares = 0

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        grid.append(line.rstrip())

def rotate_grid_point_90_cw_pure(pos, pivot):
    i, j = pos
    pi, pj = pivot
    di, dj = i - pi, j - pj
    return (pi + dj, pj - di)

def isTree(input: str):
    return input == "#"

def hasTree(i: int, j: int):
    return 0 <= i < len(grid) and 0 <= j < len(grid[i]) and isTree(grid[i][j])

def squaresCreated(i: int, j: int):
    possibleLengths = []
    squares = 0

    # non rotated squares (less costly algo)
    for k in range(j+1, len(grid[i])):
        if isTree(grid[i][k]):
            possibleLengths.append(k - j)
    for length in possibleLengths:
        if hasTree(i+length, j) and hasTree(i+length, j+length):
            squares += 1

    # rotated squares, only checks for trees diagonal of current tree
    possibleCorners = []
    for y in range(i+1, len(grid)):
        for x in range(j+1, len(grid[i])):
            if isTree(grid[y][x]):
                # top right
                possibleCorners.append([y, x])
    for corner in possibleCorners:
        coords1 = rotate_grid_point_90_cw_pure(corner, (i, j))   # left corner
        if hasTree(*coords1):
            coords2 = rotate_grid_point_90_cw_pure((i, j), coords1)  # bottom corner
            if hasTree(*coords2):
                squares += 1
        
    return squares

for i, line in enumerate(grid):
    for j, char in enumerate(line):
        if isTree(char):
            nbSquares += squaresCreated(i,j)

print(nbSquares)