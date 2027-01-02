class Solution(object):
    def secondHighest(self, s):
        lst = []
        for i in s:
            if i in "0123456789" and int(i) not in lst:
                lst.append(int(i))
        if len(lst) >= 1:
            a = max(lst)
        else:
            return -1
        lst.remove(a)
        if len(lst) >= 1:
            b = max(lst)
            return b
        else:
            return -1
        