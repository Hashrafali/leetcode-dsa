# Remove Element

## Problem
Given an integer array and a value val, remove all occurrences
of val in-place.

Return the number of elements that are not equal to val.
The first k elements must contain the remaining valid elements.
## Approach
- Initialize a write pointer k = 0.
- Traverse every element in the array.
- If the current element is not equal to val:
  - Copy it to nums[k].
  - Increment k.
- Return k.

## Complexity
- Time: O(n)
- Space: O(1)
