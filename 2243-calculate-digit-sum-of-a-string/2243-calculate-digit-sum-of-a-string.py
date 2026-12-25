class Solution(object):
    def digitSum(self, s, k):
        while len(s) > k:
            ans = ""

            for i in range(0, len(s), k):
                t = 0

                for j in range(i, min(i+k, len(s))):
                    t += int(s[j])

                ans += str(t)
            
            s = ans
        return s
        