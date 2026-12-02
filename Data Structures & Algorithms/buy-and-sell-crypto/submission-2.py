class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = float('inf')
        ans = 0 
        for p in prices:
            if p < buy:
                buy = p
            else : 
                ans = max (ans, p - buy)
        return ans 
