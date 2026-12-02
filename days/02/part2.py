# making a table with pandas
# wonder if there's a better/cleaner way to map strings to numbers here
import pandas as pd

df = pd.read_csv("table.csv")

row_names = {
    0: "r",
    1: "o",
    2: "y",
    3: "g",
    4: "b",
    5: "v"
}

df = df.rename(index=row_names)

with open("input.txt") as f:
    instructions = [x for x in f.readline().strip()]

order = ['r', 'v', 'b', 'g', 'y', 'o']
sorted_instr = sorted(instructions, key=lambda x: order.index(x))

# don't want to try to iterate over something that doesnt exist (the -1th element)
total = df["r"][sorted_instr[0]]
for i in range(1, len(sorted_instr)):
    total += df[sorted_instr[i-1]][sorted_instr[i]]  # all the pandas nonsense is just to make this line easier to read... did it work? could be a function

print(total)