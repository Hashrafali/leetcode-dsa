class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i-v)] += 1
                diff[min(n, i+v+1)] -= 1

        cover = 0
        dark = [False] * n

        for i in range(n):
            cover += diff[i]
            dark[i] = (cover == 0)

        ans = 0
        i = 0

        while i < n:
            if dark[i]:
                ans += 1
                i += 3
            else:
                i += 1

        return ans
