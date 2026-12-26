class Solution(object):
    def separateDigits(self, nums):
        lst = []
        for i in nums:
            for ch in str(i):
                lst.append(int(ch))
        return lst