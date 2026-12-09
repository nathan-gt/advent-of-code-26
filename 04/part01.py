from itertools import product


possible_colors = "roygbv"
codes = []
shortest_nb_of_instructions = 0


# replace every question mark in a string with every combination of the given characters
def replace_question_marks(text: str, chars: str | list[str] | set[str]) -> list[str]:
    options = list(chars)
    choices = [options if ch == "?" else [ch] for ch in text]
    return ["".join(combo) for combo in product(*choices)]


with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        codes.append(line.rstrip())

for code in codes:
    colors = "" # colors in the code
    for char in code:
        if char != "?" and char not in colors: 
            colors += char
    
    if len(colors) < 2: # all ? or just one color in code
        print(f"Code: {code}, only <=1 colors so pattern is 1 character")
        shortest_nb_of_instructions += 1
        continue
    
    patterns = [] # every patterns found
    colors_remaining = colors
    # shortest pattern must be >= len(colors)
    # if first char is a color, then pattern must start with first characters
    first_color = ""
    for i in range(len(code)):
        if len(code) - i >= len(colors): # if there's still enough characters for a full pattern
            for j in range(len(code) - i):
                patterns.append(code[i:len(colors)+i+j])

    patterns = sorted(set(patterns), key=len)
    
    # replaces ? with every possible combinations of colors already present
    if "?" in code:
        patterns_without_marks = []
        for pattern in patterns:
            patterns_without_marks += (replace_question_marks(pattern, colors))
        patterns = sorted(set(patterns_without_marks), key=len)
    
    shortest = ""
    for pattern in patterns:
        matches = True
        for i in range(len(code)):
            if code[i] != "?" and pattern[i%len(pattern)] != code[i]:
                matches = False
                break
        if matches:
            shortest = pattern
            break
            
    print(f"Code: {code}, Shortest Pattern found: {shortest}")
    shortest_nb_of_instructions += len(shortest)

print(f"shortest_nb_of_instructions: {shortest_nb_of_instructions}" )