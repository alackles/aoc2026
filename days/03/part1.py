with open("input.txt") as f:
    forest = [list(y) for y in [x.strip() for x in f.readlines()]] # this is the kind of thing i'm supposed to use map for, right?

row_size = len(forest[0]) # 141
squares = 0

for i, row in enumerate(forest):
    # each row of the forest
    for j, col in enumerate(row):
        if forest[i][j] == '#':
            for k in range(1, row_size - i): # only check until the end of the row
                if j+k < row_size and forest[i+k][j] == '#':  # only check the columns if we're still far enough along to check down?
                    if forest[i][j+k] == '#' and forest[i+k][j+k] == '#':
                        squares += 1

print(squares)


