# before attempting part 1

Okay.... squares. I can see how this puzzle input is going to get unwieldy, but the input itself is only 141 x 141 (I think; I haven't checked it exactly, but it's 141 lines and I assume it's 141 x 141.

Let's index by i and j like regular.

I'm thinking if I pick the upper-left corner of a square, then checking if it is a square of size n x n just requires checking if plot[i+n][j], plot[i][j+n], and plot[i+n][j+n] are all also `#`s. This doesn't seem too bad and we'd just have to somehow handle what happens if those bounds are off the chart (probably something to handle in the for-loop? like, for i in range from here to the end of the chart horizontally... if we run out of space horizontal no need to check vertical because it can't be a square.)

I guess the other trick is how to parse this, in this case a list of lists of chars is fine since we're enumerating by numbers and don't need row or column labels. 

# after attempting part 1 

Okay, the logic was messier than I expected, but that's okay. I liked the `j + k < row_size` trick. That felt like something I've learned over the last few years that I wouldn't have known to do before, especially checking that before the `and`.

# before attempting part 2

Okay, what the hell does ROTATED actually MEAN. Because those aren't squares anymore.

It seems like maybe flattening out the grid could help make this less unwieldy but I can't think how. 

I'm thinking of what the rotation actually looks like.

If you have a square at like,

(0, 0) (0, 4), (4, 0), (4, 4)

Then you could also have a square at

(0, 1), (1, 4), (3, 0), (4, 3)

Or you could have one at

(0, 2), (2, 4), (2, 0), (4, 2)

The rotation performs this operation:

(0, +1) (+1, 0) (-1, 0), (0, -1)

I THINK this will work but what if you rotate it the other way? Will that show up as a different kind of square? 

Like a left rotation for the (0,0)(0,4)(4,0)(4,4) square would look like

(1,0), (0,3), (4,1), (3,4)

so that would be

(+1, 0), (0,-1), (0, +1), (-1,0)

You could check rotations of each of those until they get to the diamond case. You'd know you're there because the coordinates are mirrors of each other.

So how is a "square" defined now?

I feel like there must be an easier way for this one than checking every single rotation but let's think through it. 

I guess I could try it first and then see what the problem ends up being.

# claude's help

I talked with Claude a bit about this and this is the part that it mentioned that I think I want to look at closer.

Claude's phrasing:

```
- A square is a start point p and one side vector v = (a,b)
- The next side is v turned a quarter-turn. In (row, col) coordinates that's the map R(a, b) = (b, -a). It's linear and it's one line of code.
- The four corners are p, p+v, p+v+RV, p+RV. Once p and v are chosen, everything else is fixed.

Python's complex numbers fit this well: store a cell as r + c*1j, and the quarter-turn is multiplying by -1j. That's why AoC people use them for grid problems.
```

I'm going to walk through this slowly because I feel like this will help me understand the problem a lot better.


A square is a start point p = (r, c). 

The top right point of the square can be defined by the vector v1 = (a, b), and the bottom left point of the square can be defined as v2 = (b, -a). In the "n-square" case b is always 0. 

Then the bottom-right point of the square can be computed by p + v1 + v2. (this is why claude is calling it "Rv", because it's R(a,b) applied to v; I see.)

I'm a little confused about the "Python's complex numbers fit this well" thing. I guess it's saying what you could do is say point `p1 = r + c*1j`, and then `p2 = p*-1j`, but I think this introduces a layer of abstraction that I'm not comfortable with right now. 

The "rule" so each square is counted once should be, I think, that v should always have a > 0. 

I'll try to generate the four corners now.


# after attempting part 2 