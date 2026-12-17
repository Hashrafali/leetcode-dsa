class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n=len(nums)
        left = [2] * n
        right = [2] * n
        left[0] = 1
        right[-1] = 1
        for i in range(2,n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
        for i in range (n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1
        ans = max(max(left), right[1] + 1, left[n-2] + 1)

        for i in range(1, n-1):
            ans = max(ans, left[i-1] + 1, right[i+1] + 1)

            gap = nums[i+1] - nums[i-1]

            if gap % 2 == 0:
                d = gap // 2
                a = 1
                b = 1

                if i >= 2 and nums[i-1] - nums[i-2] == d:
                    a = left[i-1]

                if i+2 < n and nums[i+2] - nums[i+1] == d:
                    b = right[i+1]

                ans = max(ans, a + 1 + b)

        return ans
