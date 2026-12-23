class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        low = 0
        high = 0
        sum = 0
        res = float('inf')
        while high < len(nums):
            sum += nums[high]
            while sum >= target:
                length = high - low + 1
                res = min(res, length)
                sum = sum - nums[low]
                low = low + 1
            high += 1
        if res == float('inf'):
            return 0
        return res
