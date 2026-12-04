possible_colors = "roygbv"
codes = []
shortest_nb_of_instructions = 0

def replace_question_marks(string: str) -> list :
    nb_marks = string.count("?")
    



with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        codes.append(line.rstrip())

for code in codes:
    colors = "" # colors in the code
    for char in code:
        if char != "?" and char not in colors: 
            colors += char
    
    if len(colors) < 2: # all ? or just one color in code
        shortest_nb_of_instructions += 1
        break
    
    patterns = [] # every patterns found
    colors_remaining = colors
    shortest = len(colors)
    # shortest pattern must be >= len(colors)
    # if first char is a color, then pattern must start with first characters
    first_color = ""
    for i in range(len(code)):
        if len(code) - i >= len(colors): # if there's still enough characters for a full pattern
            for j in range(len(code) - i):
                patterns.append(code[i:len(colors)+i+j])

    patterns = sorted(set(patterns), key=len)
            




    shortest_nb_of_instructions += shortest

    

print(f"shortest_nb_of_instructions: {shortest_nb_of_instructions}" )