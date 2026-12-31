class Solution(object):
    def findCenter(self, edges):
        lst = []
        for i in edges:
            for j in i:
                lst.append(j)
        dic = {}
        for i in lst:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] = dic[i] + 1
        for i,j in dic.items():
            if j != 1:
                return i