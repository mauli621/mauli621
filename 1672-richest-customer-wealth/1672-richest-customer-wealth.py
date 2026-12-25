class Solution(object):
    def maximumWealth(self, accounts):
        b = 0
        
        for i in accounts:
            sum = 0
            for j in i:
                sum = sum + j
            if sum > b:
                b = sum
        return b
        