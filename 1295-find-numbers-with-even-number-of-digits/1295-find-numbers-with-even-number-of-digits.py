class Solution(object):
    def findNumbers(self, nums):
        lst = []
        for i in nums:
            if len(str(i)) % 2 == 0:
                lst.append(i)

        return len(lst)

        