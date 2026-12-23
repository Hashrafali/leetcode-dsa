class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = 0
        current = 0
        for i, ch in enumerate(s):
            current +=i - last.get(ch,-1)
            ans += current
            last[ch] = i
        return ans
