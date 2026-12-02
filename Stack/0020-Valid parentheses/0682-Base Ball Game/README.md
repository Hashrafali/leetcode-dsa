# LeetCode 682 - Baseball Game

## Problem
Given a list of operations representing scores in a baseball game, calculate the total score.

Each operation can:
- Add a number to the record.
- `+` add the previous two scores.
- `D` add double the previous score.
- `C` remove the previous score.
- 
## Approach
Use a stack to store the valid scores.

For each operation:
- Number → convert to integer and push it.
- `+` → push the sum of the last two scores.
- `D` → push double the last score.
- `C` → remove the last score.

Return the sum of all scores in the stack.

## Complexity
Time: O(n)
Space: O(n)
