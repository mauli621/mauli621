class Solution(object):
    def findMissingElements(self, nums):
        mi = min(nums)
        ma = max(nums)
        s = sorted(nums)
        lst = []
        for i in range(mi,ma+1):
            if i not in s:
                lst.append(i)
        return lst