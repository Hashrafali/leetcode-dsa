# LeetCode 225 - Implement Stack using Queues

## Problem
Implement a last-in-first-out (LIFO) stack using only queue operations.

## Approach
Use one queue.

When pushing an element, add it to the queue and then rotate the previous elements behind it.
This makes the newly added element appear at the front of the queue.

Then:
- `pop()` removes the front element.
- `top()` returns the front element.
- `empty()` checks whether the queue is empty.

## Complexity
Push: O(n)
Pop: O(1)
Top: O(1)
Empty: O(1)
