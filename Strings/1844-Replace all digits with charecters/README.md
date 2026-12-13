# Replace All Digits with Characters

## Problem
Given a string containing lowercase letters at even indices
and digits at odd indices, replace every digit with the
character obtained by shifting the previous letter forward
by that digit's value.

Return the modified string.
## Approach
- Convert the string into a list because Python strings are immutable.
- Iterate through the odd indices (1, 3, 5, ...).
- Convert each digit character into an integer.
- Use ord() to get the previous character's numeric value.
- Add the digit to that value.
- Use chr() to convert the result back into a character.
- Join the list and return the final string.

## Complexity
- Time: O(n)
- Space: O(n)
