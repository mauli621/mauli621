class Solution(object):
    def runningSum(self, nums):
        lst = []
        s = 0
        for i in nums:
            s = s + i
            lst.append(s)
        return lst

        