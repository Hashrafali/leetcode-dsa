# 3842. Toggle Light Bulbs

## Problem
There are 100 bulbs, initially off. Each number in
the input toggles the corresponding bulb.
Return the numbers of bulbs that remain on in
ascending order.
## Approach
1. Create an array of 101 zeros to track bulb states.
2. Toggle each bulb using XOR with 1.
3. Scan bulb numbers from 1 to 100.
4. Return the numbers whose state is 1.

## Complexity
- Time: O(n + 100), where n is the input length.
- Space: O(1), because there are exactly 100 bulbs.
