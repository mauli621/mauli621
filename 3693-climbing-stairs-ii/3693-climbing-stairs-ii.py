class Solution(object):
    def climbStairs(self, n, costs):
        a = b = float('inf')
        c = 0  
        for cost in costs:
            nxt = cost + min(c + 1, b + 4, a + 9)
            a, b, c = b, c, nxt
            
        return c
        
        