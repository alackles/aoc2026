with open("input.txt") as f:
    forest = [list(y) for y in [x.strip() for x in f.readlines()]] # this is the kind of thing i'm supposed to use map for, right?

row_size = len(forest[0]) # 141
squares = 0

# function to generate all sets of coordinates to check given a starting location and a side length
def corners(p1, p2, n):
    max_coord = row_size # i know this is a bad global var and also a useless reassignment, i'm putting it in here in case i feel like changing it to make it better
    vectors = []
    for i in range(n):
        vectors.append((i, n-i))
    corners = []
    for vec in vectors:
        a = (p1, p2)
        b = (p1 + vec[0], p2 + vec[1])
        c = (p1 + vec[1], p2 - vec[0])
        d = (p1 + vec[0] + vec[1], p2 + vec[1] - vec[0])
        # we should make sure each corner is legal
        # first check neither c nor d is negative (the others can't be)
        if c[1] >= 0 and d[1] >= 0:
            # then check to make sure we haven't run off the edges of the map with 
            if b[0] < max_coord and b[1] < max_coord and c[0] < max_coord and d[0] < max_coord and d[1] < max_coord:
                corners.append((a, b, c, d))
    return corners



for i, row in enumerate(forest):
    # each row of the forest
    for j, col in enumerate(row):
        if forest[i][j] == '#':
            for k in range(1, row_size - i): # only check until the end of the row
                for corner in corners(i, j, k):
                    if forest[corner[1][0]][corner[1][1]] == '#' and forest[corner[2][0]][corner[2][1]] == '#' and forest[corner[3][0]][corner[3][1]] == '#':
                        squares += 1


print(squares)

