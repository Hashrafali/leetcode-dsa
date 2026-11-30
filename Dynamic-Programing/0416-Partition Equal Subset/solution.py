class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total=sum(nums)
        if total % 2:
            return False

        target = total//2
        dp={0}
        for num in nums:
            dp |={x+num for x in dp}
        return target in dp
        
