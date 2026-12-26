class Solution(object):
    def maximumCount(self, nums):
        pos = 0
        neg = 0
        for i in nums:
            if i > 0:
                pos = pos + 1
            elif i < 0:
                neg = neg + 1
        return max(pos,neg)