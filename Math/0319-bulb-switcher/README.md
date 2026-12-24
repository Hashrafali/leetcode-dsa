# 319. Bulb Switcher

## Problem
There are n bulbs, initially off. In round i, toggle every
bulb whose position is a multiple of i. Return the number
of bulbs still on after n rounds.
## Approach
1. A bulb is toggled once for each divisor of its position.
2. Divisors come in pairs, except when a divisor is the
   square root of a perfect square.
3. Only perfect-square positions have an odd divisor count
   and therefore remain on.
4. Return the integer square root of n.

## Complexity
- Time: O(1) for the problem's bounded integer input.
- Space: O(1).
