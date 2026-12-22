class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        freq = sorted(count.values())
        remove = max(0,len(freq) - k)
        return sum(freq[:remove])
