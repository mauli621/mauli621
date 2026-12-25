class Solution(object):
    def isSameAfterReversals(self, num):
        original = num
        s = 0
        while num > 0:
            d = num % 10
            s = s * 10 + d
            num = num // 10

        a = 0
        while s > 0:
            d = s % 10
            a = a * 10 + d
            s = s // 10

        if original == a:
            return True
        else:
            return False