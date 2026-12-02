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
    instructions = f.readline().strip()

# don't want to try to iterate over something that doesnt exist (the -1th element)
total = df["r"][instructions[0]]

for i in range(1, len(instructions)):
    total += df[instructions[i-1]][instructions[i]]  # all the pandas nonsense is just to make this line easier to read... did it work? could be a function

print(total)