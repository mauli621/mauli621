class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        lst = []
        for i in range(len(nums)):
            s = 0
            for j in range(len(nums)):
                if i != j and nums[i] > nums[j]:
                    s = s + 1
            lst.append(s)
        return lst
        