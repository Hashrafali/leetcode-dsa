# 672. Bulb Switcher II

## Problem
All n bulbs start on. Four buttons toggle all bulbs,
even-numbered bulbs, odd-numbered bulbs, or bulbs
numbered 1, 4, 7, ... . Count distinct configurations
after exactly `presses` button presses.
## Approach
1. Keep only the first min(n, 3) bulbs. Their states
   determine the rest because the toggle patterns repeat.
2. If presses is 0, only the initial state is possible.
3. Otherwise, use the number of bulbs and presses to
   select the count of distinct states.

## Complexity
- Time: O(1)
- Space: O(1)
