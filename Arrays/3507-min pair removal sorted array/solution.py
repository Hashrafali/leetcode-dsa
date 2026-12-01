class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        class Solution:
        arr = nums[:]
        ans = 0

        def is_sorted(a):
            for i in range(1, len(a)):
                if a[i] < a[i - 1]:
                    return False
            return True

        while not is_sorted(arr):

            k = 0
            s = arr[0] + arr[1]

            for i in range(1, len(arr) - 1):
                t = arr[i] + arr[i + 1]

                if t < s:
                    s = t
                    k = i

            arr[k] = s
            arr.pop(k + 1)

            ans += 1

        return ans
