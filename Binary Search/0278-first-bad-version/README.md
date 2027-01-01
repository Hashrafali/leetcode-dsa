# 278. First Bad Version

## Problem
Given n versions, find the first bad version.

Once a version is bad, all versions after it are also bad.

Use the isBadVersion API to identify the first bad version
while minimizing API calls.
## Approach
1. Initialize left = 1 and right = n.
2. Calculate the middle version.
3. If isBadVersion(mid) is True:
   - The first bad version is mid or before it.
   - Move right = mid.
4. Otherwise:
   - The first bad version is after mid.
   - Move left = mid + 1.
5. Return left when left == right.

## Complexity
- Time: O(log n)
- Space: O(1)
