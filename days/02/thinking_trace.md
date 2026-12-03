# before attempting part 1

My first thought was "I have no idea what is going on here", but my second thought was to actually read the puzzle carefully and understand the input is _always_ of the type `roygbvroygbv` over and over again. So it's only the instruction set that varies. 

I was thinking I'd have to track both the input and the instruction set on two different loops, and then later realized it could be considered a sort of LCS problem; find the smallest length of the `roygbvroygbv` repeat which contains the subsequence of the instruction set. Like, an instruction set `ogv` would be contained within `roygbv` and so the length would be 5 (the first `r` doesn't count). But then I thought that sounded 

But now I'm thinking maybe that you could actually directly calculate the distances just from the sequence; like, `ogv` is a meaningful sequence because you're taking the distance between `g` and `o` every time and that's never going to change because the sequence is always `roygbv`. So what you need is sort of a mapping of text to numbers... like, the distance between two of the same letter is always going to be 6. Need to do a couple out first.

distance of 1:
o - r, y - o, g - y, g - b, v - b, r - v

distance of 2:
o - v (so you could chain o -r and r - v), y - r (same thing here; y - o and o - r)

maybe a lookup table here; from on the x axis, to on the y axis
   start at ->   
   r  o  y  g  b  v
r  6  5  4  3  2  1
o  1  6  5  4  3  2
y  2  1  6  5  4  3
g  3  2  1  6  5  4
b  4  3  2  1  6  5
v  5  4  3  2  1  6

so like table['b']['b] = 6. 

I'll try doing it this way first and see what happens.

The problem here is it might not be robust to part 2, but, we'll see. We can always return to the LCS version.

# after attempting part 1

it worked on toy input `vvvvvv`, so I tried on the full input but it didn't work. I'll try the other toy inputs now.

Oh, something's flipped. `vbgyor` produces 10, but `roygbv` produces 31. Neither are quite right. `roygbv` should be 11 and `vbgyor` should be 30. I bet I'm doing it in the wrong order in the table call.

# before attempting part 2

Okay, that worked! Well, the new one seems like what it really needs is just to sort the input (r > o > y > g > b > v) and then run the program? Or, you could rewrite the whole program because this is kind of a different problem. it's: calculate how many r's and multiply by 6, then calculate how man o's...

Wrong, the sort is (r, v, b, g, y, o). That's what produces the maximum distance each time because you have to traverse as much of the string as possible each time. So sort that way, multiply each of the "runs" by 6, and then add the distance between however many transitions there are? Or honestly just sort it and run the program again, which I'll probably do because it isn't that computationally more expensive since I already built all the other stuff. Time to figure out how to sort by keys. 