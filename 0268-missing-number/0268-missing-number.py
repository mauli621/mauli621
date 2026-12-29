class Solution(object):
    def missingNumber(self, nums):
        m = max(nums)
        for i in range(m):
            if i not in nums:
                return i
        else:
            return m + 1
        