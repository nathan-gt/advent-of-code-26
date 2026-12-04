grid = []
nbSquares = 0

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        grid.append(line.lstrip())

def isTree(input: str):
    return input == "#"

def squaresCreated(i: int, j: int):
    possibleLengths = []
    squares = 0
    for k in range(j+1, len(grid[i])):
        if isTree(grid[i][k]):
            possibleLengths.append(k - j)
    for length in possibleLengths:
        try:
            if  isTree(grid[i][j+length]) and \
                isTree(grid[i+length][j]) and \
                isTree(grid[i+length][j+length]):
                squares += 1
        except:
            continue
    return squares

for i, line in enumerate(grid):
    for j, char in enumerate(line):
        if isTree(char):
            nbSquares += squaresCreated(i,j)

print(nbSquares)