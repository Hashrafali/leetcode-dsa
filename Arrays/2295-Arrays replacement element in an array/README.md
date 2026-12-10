# Replace Elements in an Array

## Problem
Perform a sequence of replacement operations on an array.
Each operation replaces an existing number with a new number.
Return the final array after all operations.
## Approach
- Create a dictionary mapping each number to its index.
- Process each replacement operation [old, new].
- Find the index of old using the dictionary.
- Replace nums[index] with new.
- Update the dictionary with the new number and its index.
- Return the modified array.

## Complexity
- Time: O(n + m)
- Space: O(n)
