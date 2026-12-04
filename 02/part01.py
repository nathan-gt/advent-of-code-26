route = "roygbv"
currIndex = 0
distance=0
instructions=""

with open("input.txt", "r", encoding="utf-8") as f:
    instructions = f.readline().lstrip()

for char in instructions:
    while True:
        currIndex= (currIndex+1) % len(route)
        distance +=1
        if route[currIndex] == char: break

print(f"Distance: {distance}" )