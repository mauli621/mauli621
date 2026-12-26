class Solution(object):
    def differenceOfSum(self, nums):
        ans = sum(nums)
        s = 0
        for i in nums:
            while i > 0:
                d = i % 10
                s = s + d
                i = i // 10
        return ans - s