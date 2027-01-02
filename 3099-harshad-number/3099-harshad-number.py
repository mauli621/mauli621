class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        temp = x
        s = 0
        while x > 0:
            a = x % 10
            s = s + a
            x = x // 10
        if temp % s == 0:
            return s
        else:
            return -1