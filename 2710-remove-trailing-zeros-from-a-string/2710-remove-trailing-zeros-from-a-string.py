class Solution(object):
    def removeTrailingZeros(self, num):
        n = list(num)
        for i in range(len(n)-1, -1, -1):
            if n[i] == "0":
                n.pop()
            else:
                break
        return "".join(n)
        