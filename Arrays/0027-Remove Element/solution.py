class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k=0
        for i in range(len(nums)):
            if chatgptnums[i] != val:
                nums[k] = nums[i]
                k+=1
        return k
