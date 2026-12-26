class Solution(object):
    def maximizeSum(self, nums, k):
        s = 0
        for i in range(k):
            a = max(nums)
            s = s + a
            nums.remove(a)
            nums.append(a+1)
        return s
        