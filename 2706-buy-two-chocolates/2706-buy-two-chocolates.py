class Solution(object):
    def buyChoco(self, prices, money):
        a = sorted(prices)
        s = a[0] + a[1]
        if s == money:
            return 0
        elif s > money:
            return money
        else:
            return money-s