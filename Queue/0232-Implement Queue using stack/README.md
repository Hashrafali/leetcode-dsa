# LeetCode 232 - Implement Queue using Stacks

## Problem
Implement a First-In-First-Out (FIFO) queue using only two stacks.
The queue must support push, pop, peek, and empty operations.
## Approach
Use two stacks:
- `input_stack` stores newly added elements.
- `output_stack` provides elements in queue order.
For push, add the element to `input_stack`.
For pop and peek, if `output_stack` is empty, move all elements from `input_stack` into `output_stack`.
This reverses the order, placing the oldest element on top.
For empty, check whether both stacks are empty.

## Complexity
Push: O(1)
Pop: O(1) amortized
Peek: O(1) amortized
Empty: O(1)
Space: O(n)
