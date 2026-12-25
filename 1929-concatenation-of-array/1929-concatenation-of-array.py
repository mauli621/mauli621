class Solution(object):
    def getConcatenation(self, nums):
        lst = []
        for i in nums:
            lst.append(i)
        for i in nums:
            lst.append(i)
        return lst
        