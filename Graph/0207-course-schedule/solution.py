class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        from collections import deque
        graph = [[] for _ in range(numCourses)]
        degree = [0] * numCourses

        for a, b in prerequisites:
            graph[b].append(a)
            degree[a] += 1

        q = deque(i for i in range(numCourses) if degree[i] == 0)
        count = 0

        while q:
            node = q.popleft()
            count += 1

            for nxt in graph[node]:
                degree[nxt] -= 1
                if degree[nxt] == 0:
                    q.append(nxt)

        return count == numCourses
