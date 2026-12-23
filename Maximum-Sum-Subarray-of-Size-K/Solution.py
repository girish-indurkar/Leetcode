class Solution:
    def maxSubarraySum(self, arr, k):
        low = 0
        high = k - 1
        window_sum = 0

        # Calculate the sum of the first window
        for i in range(k):
            window_sum += arr[i]

        res = window_sum

        # Slide the window
        while high < len(arr) - 1:
            low += 1
            high += 1

            window_sum -= arr[low - 1]
            window_sum += arr[high]

            res = max(res, window_sum)

        return res
