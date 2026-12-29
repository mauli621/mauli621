class Solution(object):
    def singleNumber(self, nums):
        lst = []
        for i in nums:
            if i not in lst:
                lst.append(i)
            else:
                lst.remove(i)
        return lst[0]