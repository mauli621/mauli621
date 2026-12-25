class Solution(object):
    def countDigits(self, num):
        if len(str(num)) == 1:
            return 1
        else:
            a = str(num)
            c = 0
            for i in a:
                if num % int(i) == 0:
                    c+=1
            return c