class Solution(object):
    def removeElement(self, nums, val):
        c = 0
        newlst = []
        for i in range(len(nums)):
            if nums[i] != val:
                nums[c] = nums[i]
                c = c + 1
        return c
        