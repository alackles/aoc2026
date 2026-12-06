# before attempting part 1

thought about this all day, went through a long conversation w/ Emma about bioinformatics / sequence alignment / etc, emma said probably just check all length 1 and all length 2 etc., i was like probably, still didn't attempt it because it seemed too hard, now inebriated, looked at the problem again, thought oh i'll need regex in some way & emma's right the input is tractable with that method, not doing it tonight because I can't put it into Python (see: inebriated) so I'm just writing it down here

- split up the string on any run of question marks into a list
- check all the strings in that list against the full string it came from & see if they (regex) match
- ???
- do that again
- whatever stupid bullshit AOC wants to turn its solution into an integer (cool compression algorithm though actually)

# day 2 

Okay coming back to this I think I'm going to try to see how many problems we actually need to check in a way. Like, the strings are actually quite short, so let's grab all of the ones that are just question marks or just a single letter first, then all the ones that are just two letters in isolation, and then see how many ones are left and start working from there.

Okay I've actually cut the pattern input down by quite a lot by doing some clever things. 

A couple more patterns I guess I'm seeing:

any string which is a character, then an odd number of question marks, then another character, will have a min length of 3 (e.g. `v?y`)

any string which is a character, then an even number of question marks, then another character, will instead have a min length of 2 (e.g. `v??y` could be `vyvy`)

I guess I'll just keep pulling these out into cases until I see some kin dof better general pattern.

## another attempt

I have not found a general pattern and am actually becoming less confident I have an approach, I think it's time to talk it through with the robot.