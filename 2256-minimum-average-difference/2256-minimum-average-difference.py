class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        a = float('inf')
        ans = 0
        n = len(nums)
        total = sum(nums)
        prefix = 0

        for i in range(n):
            prefix += nums[i]
            x = prefix // (i+1)

            if i == n-1:
                y = 0
            else:
                y = (total-prefix) // (n-i-1)

            z = abs(x-y)

            if z < a:
                a = z
                ans = i

        return ans