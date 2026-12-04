arr = []
with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.rstrip()
        found = False
        for i, couple in enumerate(arr):
            if(line == couple[0]):
                found = True
                couple[1]+=1
                insert = arr.pop(i)
                for j in range(i, -1, -1):
                    if insert[1]-1 != arr[j][1] or j == 0:
                        arr.insert(j, insert)
                        break
        if not found: arr.append([line, 1])
        
print(f"The top 3 ids are:\n ${arr[0]}, ${arr[1]}, ${arr[2]}, \nAnswer: {arr[0][1]*arr[0][2]*arr[0][2]}")