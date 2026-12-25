class Solution(object):
    def countEven(self, num):
        c = 0
        for i in range(1, num+1):
            s = 0
            while i > 0:
                d = i % 10
                s = s + d
                i = i // 10
            if s % 2 == 0:
                c += 1
        return c