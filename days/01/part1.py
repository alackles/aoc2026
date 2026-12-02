from collections import defaultdict

# technically i could probably go through this just once, instead of turning it into a list
# but i like explicitly turning the text input into a data structure of the form i'm mentally working with
# (in this case a list of numbers)
with open("input.txt") as f:
    ids = [int(line.strip()) for line in f.readlines()]


# i don't often use defaultdicts. i'm trying them out.
d = defaultdict(int)

for id in ids:
    d[id] += 1

# this was the canonical sort-by-value that I found that made the most sense to me, because lambda functions have always confused me.
# but i suspect the other version will be nicer for part 2, so we'll see.
sorted_d =  sorted(d, key=d.get, reverse=True)
print(sorted_d[0]*sorted_d[1]*sorted_d[2])