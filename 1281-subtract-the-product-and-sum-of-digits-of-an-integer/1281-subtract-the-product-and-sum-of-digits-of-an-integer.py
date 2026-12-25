class Solution(object):
    def subtractProductAndSum(self, n):
        m = 1
        s = 0
        while n > 0:
            d = n % 10
            m = m * d
            s = s + d
            n = n // 10
        ans = m - s
        return ans
        