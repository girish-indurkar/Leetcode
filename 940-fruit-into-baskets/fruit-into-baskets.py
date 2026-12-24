class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        low = 0
        ans = 0
        m = {}
        k = 2
        for high in range(len(fruits)):
            m[fruits[high]] = m.get(fruits[high], 0) + 1
            while len(m) > k:
                m[fruits[low]] -= 1
                if m[fruits[low]] == 0:
                    del m[fruits[low]]
                low += 1
        
            if len(m) <= k:
                res = high - low + 1
                ans = max(res, ans)
        return ans