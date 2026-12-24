class Solution:
    def longestKSubstr(self, s, k):
        # code here
        mp = {}
        low = 0
        ans = -1

        for high in range(len(s)):

            mp[s[high]] = mp.get(s[high], 0) + 1

            while len(mp) > k:
                mp[s[low]] -= 1

                if mp[s[low]] == 0:
                    del mp[s[low]]

                low += 1

            if len(mp) == k:
                res = high - low + 1
                ans = max(ans, res)

        return ans
        
