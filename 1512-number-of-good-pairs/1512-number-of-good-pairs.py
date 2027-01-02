class Solution(object):
    def numIdenticalPairs(self, nums):
        lst = []
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i] == nums[j] and i < j:
                    lst.append((i,j))   
        return len(lst)