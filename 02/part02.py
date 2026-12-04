route = "roygbv"
currIndex = 0
distance=0
instructions=""

with open("input.txt", "r", encoding="utf-8") as f:
    instructions = f.readline().lstrip()

# Rearrange
rearranged = ""
dict = {"r" : 0, "o" : 0, "y" : 0, "g" : 0, "b" : 0, "v" : 0,}

for char in instructions:
    dict[char] += 1

for i in range(dict["r"]):
    rearranged += "r"
dict.pop("r")

for key, value in reversed(dict.items()):
    for i in range(value):
        rearranged += key

# count
for char in rearranged:
    while True:
        currIndex= (currIndex+1) % len(route)
        distance +=1
        if route[currIndex] == char: break

print(f"Distance: {distance}" )