# Course Schedule

## Problem
You are given a number of courses and a list of prerequisites.

Each prerequisite [a, b] means course b must be completed
before course a.

Return true if all courses can be completed.
Otherwise, return false.
## Approach
- Build a directed adjacency list.
- Calculate the indegree of every course.
- Add all courses with indegree 0 to a queue.
- Process courses from the queue.
- Reduce the indegree of their dependent courses.
- If a dependent course reaches indegree 0, add it to the queue.
- Count the number of processed courses.
- If all courses are processed, return true.
- Otherwise, a cycle exists, so return false.

## Complexity
- Time: O(V + E)
- Space: O(V + E)
