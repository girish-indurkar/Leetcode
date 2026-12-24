class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        high = low = 0
        m = {}
        res = 0

        for high in range(len(s)):
            m[s[high]] = m.get(s[high], 0) + 1

            while m[s[high]] > 1:
                m[s[low]] -= 1

                if m[s[low]] == 0:
                    del m[s[low]]

                low += 1

            k = high - low + 1
            res = max(res, k)

        return res