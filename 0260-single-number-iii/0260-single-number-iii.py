class Solution(object):
    def singleNumber(self, nums):
        dic = {}
        for i in nums:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] = dic[i] + 1
        lst = []
        for i,j in dic.items():
            if j == 1:
                lst.append(i)
        return lst
        