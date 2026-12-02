# before attempting part 1

My initial thought is to simply make a dictionary of keys and values where I go through the list and instantiate a new element of the dictionary if it doesn't exist, or otherwise I'd add to the value of that key. Then sort the dictionary by the top 3 values, and take the top 3 keys and multiply them together for the answer.

# after attempting parts 1 & 2

I ended up doing pretty much what I thought I'd do, but I remembered vaguely along the way that defaultdicts did exactly the behavior I was describing wanting withiout needing an if/else loop. I also ended up finding that sorting a dictionary is more confusing than I thought; I remembered there being a trick with keys and lambda functions, but I feel I don't quite understand it, and ended up using `.get`, which I hadn't seen before when I went looking for "`sort python dict by value`" online.