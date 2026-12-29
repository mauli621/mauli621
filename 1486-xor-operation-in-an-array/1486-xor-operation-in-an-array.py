class Solution(object):
    def xorOperation(self, n, start):
        lst = []
        for i in range(n):
            lst.append(start + 2 * i)
        
        a = lst[0]
        for i in range(1,len(lst)):
            a = a ^ lst[i]
        return a