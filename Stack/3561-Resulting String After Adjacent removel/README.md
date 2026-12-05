# LeetCode 3561 - Resulting String After Adjacent Removals

## Problem
* Given a string, repeatedly remove the leftmost pair of adjacent characters that are consecutive in the alphabet.
* The alphabet is circular, so `a` and `z` are also considered consecutive.
* Return the resulting string after all possible removals.
## Approach
Use a stack to process the characters from left to right.
For each character:
- If the stack is not empty, compare the current character with the top character.
- If their ASCII difference is 1 or 25, remove the top character.
- Otherwise, push the current character onto the stack.
Finally, join the remaining characters and return the result.

## Complexity
Time: O(n)
Space: O(n)
